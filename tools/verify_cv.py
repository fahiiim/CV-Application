#!/usr/bin/env python3
"""Compile and verify tailored CVs against AGENTS.md, cv_rules.json and the evidence database.

Usage:
    python tools/verify_cv.py tailored_cvs/JOB-036_Acme            # compile + verify + render PNG
    python tools/verify_cv.py --no-compile tailored_cvs/JOB-0*      # audit existing PDFs only
    python tools/verify_cv.py --json out.json tailored_cvs/JOB-036_Acme

Works on Windows (pdflatex + PyMuPDF) and on Linux without them (tectonic + poppler-utils).
Set TECTONIC=/path/to/tectonic if tectonic is not on PATH. Exit code 1 if any check FAILs.
"""
import glob, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = json.load(open(os.path.join(ROOT, "cv_rules.json"), encoding="utf-8"))
DB = json.load(open(os.path.join(ROOT, "master_evidence_database.json"), encoding="utf-8"))
A4_HEIGHT = 841.89

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


# ---------- compile ----------
def compile_tex(d):
    tex = os.path.join(d, "resume.tex")
    if shutil.which("pdflatex"):
        for _ in range(2):
            r = run(["pdflatex", "-interaction=nonstopmode", "-output-directory=" + d, tex])
        ok = os.path.exists(os.path.join(d, "resume.pdf"))
        for ext in ("aux", "log", "out"):
            p = os.path.join(d, "resume." + ext)
            if os.path.exists(p):
                os.remove(p)
        return ok, r.stdout[-1500:]
    tec = os.environ.get("TECTONIC") or shutil.which("tectonic")
    if not tec:
        sys.exit("No LaTeX engine: install pdflatex, or tectonic and set TECTONIC=/path/to/tectonic")
    r = run([tec, "-o", d, tex])
    return r.returncode == 0, r.stderr[-1500:]


# ---------- PDF reading (PyMuPDF or poppler) ----------
def pdf_pages(pdf):
    if fitz:
        return len(fitz.open(pdf))
    return int(re.search(r"Pages:\s+(\d+)", run(["pdfinfo", pdf]).stdout).group(1))


def pdf_words(pdf):
    """Words on page 1 as (x0, y0, x1, y1, text)."""
    if fitz:
        return [tuple(w[:5]) for w in fitz.open(pdf)[0].get_text("words")]
    out = run(["pdftotext", "-f", "1", "-l", "1", "-bbox", pdf, "-"]).stdout
    pat = r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>'
    import html
    return [(float(a), float(b), float(c), float(e), html.unescape(w)) for a, b, c, e, w in re.findall(pat, out)]


def pdf_text(pdf):
    if fitz:
        return "\n".join(p.get_text() for p in fitz.open(pdf))
    return run(["pdftotext", "-layout", pdf, "-"]).stdout


def render_png(pdf, d):
    if fitz:
        fitz.open(pdf)[0].get_pixmap(dpi=300).save(os.path.join(d, "resume.png"))
    else:
        run(["pdftoppm", "-r", "300", "-png", "-singlefile", "-f", "1", pdf, os.path.join(d, "resume")])


# ---------- checks ----------
def tool_regex(name):
    o = RULES.get("unverified_tool_regex_overrides", {})
    return o.get(name) or r"\b" + re.escape(name) + r"\b"


def jd_must_haves(d):
    p = os.path.join(d, "jd.md")
    if not os.path.exists(p):
        return None
    items, on = [], False
    for line in open(p, encoding="utf-8"):
        if line.startswith("#"):
            on = "must" in line.lower()
            continue
        m = re.match(r"\s*[-*]\s+(.+)", line)
        if on and m:
            items.append([a.strip() for a in m.group(1).split("|") if a.strip()])
    return items


def verify(d, compile_first=True):
    res = {"folder": os.path.basename(d.rstrip("/\\")), "fail": [], "warn": []}
    F, W = res["fail"].append, res["warn"].append
    tex_path, pdf = os.path.join(d, "resume.tex"), os.path.join(d, "resume.pdf")
    if compile_first:
        ok, log = compile_tex(d)
        if not ok:
            F("compile failed: " + log)
            return res
    src = open(tex_path, encoding="utf-8").read()
    body = src.split(r"\begin{document}", 1)[-1]
    body_nc = re.sub(r"(?<!\\)%.*", "", body)
    res["chars"] = len(src)

    # 1 page + clearance
    pages = pdf_pages(pdf)
    res["pages"] = pages
    if pages > RULES["page"]["max_pages"]:
        F(f"{pages} pages (max {RULES['page']['max_pages']})")
    words = pdf_words(pdf)
    clr = A4_HEIGHT - max(w[3] for w in words)
    res["clearance"] = round(clr, 1)
    res["fill_pct"] = round((A4_HEIGHT - clr) / A4_HEIGHT * 100, 1)
    lo, hi = RULES["page"]["clearance_min_pt"], RULES["page"]["clearance_max_pt"]
    s_lo, s_hi = RULES["page"]["clearance_sweet_spot_pt"]
    if pages == 1 and not lo <= clr <= hi:
        F(f"clearance {clr:.1f}pt outside {lo}-{hi}pt")
    elif not s_lo <= clr <= s_hi:
        W(f"clearance {clr:.1f}pt outside sweet spot {s_lo}-{s_hi}pt")

    # LaTeX source rules
    if re.search(r"--|\u2014|\u2013", body):
        F("long dash in resume.tex (use ' - ')")
    for i, line in enumerate(body_nc.splitlines(), 1):
        if re.search(r"(?<!\\)&", line) and "tabular" not in body_nc:
            F(f"unescaped & (drops out of the PDF): {line.strip()[:70]}")
    lp = re.search(r"\\section\*\{Live Projects\}(.*?)(\\section|\\end\{document\})", body, re.S)
    if lp and "github" in lp.group(1).lower():
        F("github link inside Live Projects")

    # single-line project headers
    for name, dom in re.findall(r"\\textbf\{([^}]*)\}\s*\\hfill\s*\\href\{[^}]*\}\{([^}]*)\}", body):
        first = re.sub(r"\\[a-zA-Z]+|[{}$]", "", name).split()[0]
        ys = [(w[1], w[3]) for w in words if w[4] == first]
        yd = [(w[1], w[3]) for w in words if w[4].startswith(dom.split()[0])]
        # same visual line = vertical boxes overlap by more than half the smaller box (fonts differ in box height)
        same_line = lambda a, b: min(a[1], b[1]) - max(a[0], b[0]) > 0.5 * min(a[1] - a[0], b[1] - b[0])
        if not any(same_line(a, b) for a in ys for b in yd):
            F(f"project header wraps or not found on one line: {first} ... {dom}")

    # what the recruiter reads
    text = pdf_text(pdf)
    flat = re.sub(r"\s+", " ", text)
    if body_nc.count(r"\&") > text.count("&"):
        F(f"& lost in PDF: {body_nc.count(chr(92) + '&')} in source, {text.count('&')} in PDF")
    ligs = re.findall(r"\S*[ﬀ-ﬆ]\S*", text)
    if ligs:
        F(f"ligature glyphs in PDF text (ATS may misread them; add the no-ligature block from AGENTS.md): {', '.join(sorted(set(ligs))[:5])}")
    for label, pat in RULES["banned_phrases"].items():
        m = re.search(pat, text, re.I | re.M)
        if m:
            F(f"banned ({label}): '{m.group(0)}'")
    for label, pat in RULES.get("warn_phrases", {}).items():
        m = re.search(pat, text, re.I)
        if m:
            W(f"{label}: '{m.group(0)}'")
    for m in re.finditer(r"(\d+(?:\.\d+)?)\+?\s*years", flat, re.I):
        if float(m.group(1)) > RULES["max_years_claim"]:
            F(f"years claim above evidence: '{m.group(0)}'")
    for tool in DB.get("skills_pending_confirmation", {}).get("items", []):
        m = re.search(tool_regex(tool), flat, re.I)
        if m:
            F(f"unverified tool on page: '{m.group(0)}' (confirm it in master_evidence_database.json first)")
    if RULES.get("freelance_required") and "freelance" not in flat.lower():
        W("Freelance (Jan 2023 - Jun 2025) not shown: page undercounts experience")

    # JD coverage
    mh = jd_must_haves(d)
    if mh is None:
        W("no jd.md saved in this folder")
    elif mh:
        missing = [alts[0] for alts in mh if not any(a.lower() in flat.lower() for a in alts)]
        res["jd_must_have_coverage"] = f"{len(mh) - len(missing)}/{len(mh)}"
        res["jd_missing"] = missing
        if missing:
            W("JD must-haves not on page (say so in evaluation.md, cap score at 85): " + ", ".join(missing))

    if compile_first:
        render_png(pdf, d)
    return res


def main():
    args = sys.argv[1:]
    compile_first, out_json = True, None
    if "--no-compile" in args:
        args.remove("--no-compile"); compile_first = False
    if "--json" in args:
        i = args.index("--json"); out_json = args[i + 1]; del args[i:i + 2]
    dirs = [d for a in args for d in sorted(glob.glob(a)) if os.path.isdir(d)]
    if not dirs:
        sys.exit(__doc__)
    results, bad = [], 0
    for d in dirs:
        r = verify(d, compile_first)
        results.append(r)
        status = "FAIL" if r["fail"] else "PASS"
        bad += bool(r["fail"])
        print(f"[{status}] {r['folder']}: pages={r.get('pages')} clearance={r.get('clearance')}pt "
              f"fill={r.get('fill_pct')}% chars={r.get('chars')}"
              + (f" jd={r['jd_must_have_coverage']}" if "jd_must_have_coverage" in r else ""))
        for f in r["fail"]:
            print("    FAIL", f)
        for w in r["warn"]:
            print("    warn", w)
    if out_json:
        json.dump(results, open(out_json, "w"), indent=2)
    print(f"\n{len(dirs) - bad}/{len(dirs)} passed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
