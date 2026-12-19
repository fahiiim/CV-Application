# AGENTS.md - Tailored CV Factory Guide (Evidence-First)

This repository builds recruiter-ready, ATS-friendly, **strictly 1-page A4 LaTeX CVs** for **Md. Fahim Sarker Mridul**.
When the user pastes a job post (with optional special instructions), follow the workflow below and enforce every rule.

**The goal is interviews, not a self-score.** A CV that a recruiter believes and that survives a technical interview beats a keyword-stuffed "100/100". The audit of 19 Dec 2026 (`CV_AUDIT_AND_PLAN.md`) found the old self-scored 100s averaged about 60 under an honest re-score, mainly because of invented tools, absolute claims and missing experience. Never repeat those patterns.

---

## 1. Repository Map & Single Source of Truth

- **`master_evidence_database.json`**: the only source of facts: experience, projects, metrics, education, certifications, URLs, honors.
  - `skills_verified`: the only tools and skills allowed on a CV, each mapped to the project that proves it.
  - `skills_pending_confirmation`: tools that must **never** appear on a CV until Fahim confirms the project where he used each one. Once he confirms, move the item into `skills_verified` with the project name.
  - `open_questions_for_fahim`: facts still missing. Ask about them when relevant; never guess.
  - Per-project `metric_rules`, `removed_claims` and `domain_rule` fields say which metric belongs where and what was removed.
  - If the user shares new facts in the prompt, update the database **first**, then write the CV.
- **`cv_rules.json`**: banned phrases, page limits and the maximum years claim, all enforced by the verifier. Change rules there, not in the script.
- **`tools/verify_cv.py`**: compiles, verifies and renders a CV. It runs on Windows (pdflatex + PyMuPDF) and on Linux (tectonic + poppler; set `TECTONIC=/path/to/tectonic` if it is not on PATH). The exit code is 1 if any check fails.
- **`tailored_cvs/JOB-XXX_<Company_Or_Role>/`**: one folder per job. Inspect `tailored_cvs/` for the next sequential number.
  - Required files:
    1. `jd.md`: the job post saved verbatim, plus a `## Must-have` and a `## Nice-to-have` list (format in section 5).
    2. `resume.tex`
    3. `resume.pdf` (1 page)
    4. `resume.png` (300 DPI)
    5. `evaluation.md` (honest rubric, section 6)
  - Conditional extras, whenever the job post asks for them:
    - `cover_letter.md`
    - `application_email.md` (match any mandatory `Subject:` format exactly)
    - `application_form.md`
    - `rate_card.tex`, `rate_card.pdf`, `rate_card.png`
  - Extras follow the same evidence rules as the CV.
- **Trackers to sync after every CV:**
  - `tailored_cvs/README.md`: increment the count and add a row.
  - `generation_results.json` and `updated_generation_results.json`: `{id, company, title, url, score, chars, clearance}`. `chars` is the length of `resume.tex`.
- **Masters:** `JOB-031_AI_Engineer_Master` and `JOB-032_ML_Engineer_Master` are the reference CVs. Start new AI/ML CVs from them, not from older folders: JOB-001 to 030 and 033 to 035 predate these rules and fail the verifier.

---

## 2. Evidence Rules (Zero Tolerance)

1. **No tool on the page without proof.** Every skill in the Skills section must be in `skills_verified` and should appear in a bullet or project. If a JD must-have is missing, the CV does **not** invent it: `evaluation.md` lists it as a gap.
2. **Metrics stay on their own project.** Use each project's `metric_rules`.
   - 99% extraction accuracy belongs to RightRoute.
   - `<120ms` belongs to RatedDocs and Daily Storybook AI.
   - 9.97ms / 3.8x / ~70% RAM belong to TypoFormer.
   - 40% faster deployments belongs to SparkTech.
   - Never invent latencies, percentages or counts.
3. **No absolute or unverifiable claims.** Never use "100% accuracy/relevance/grounding", "zero hallucination", or "adopted by N users/researchers". Describe the mechanism instead, e.g. "span-level citation verification so every answer cites its source". NeuroGebra = **15k+ PyPI downloads** (pepy.tech); it is an **ML framework** (symbolic-neural), never a "Python framework".
4. **No domain relabeling.** Never relabel a project's domain to mirror a JD: RatedDocs review fraud is not "fintech fraud", and the medical-imaging thesis is not "industrial inspection". State the real domain and let the transferable skill speak.
5. **Honest seniority.**
   - Earliest paid work: Jan 2023 (freelance).
   - No "N+ years" above `cv_rules.json:max_years_claim` (currently 3).
   - Never write "Senior" in a headline (the role held is Mid-Level).
   - SparkTech title line is always `Mid-Level AI Engineer (promoted from Junior AI Engineer, Jul 2026)`.
   - Team size is "3-4 engineers".
6. **Always show Freelance (Jan 2023 - Jun 2025).** Without it the page shows about 15 months of experience and fails "2+ / 3+ years" screens.
7. **Retired project:** do not feature `Neutron`, and do not move its details (BM25, libSQL, Bloom filters, crawler frontier) onto other projects.
8. **Zero recruiter red flags:** never use "anti-bot evasion", "stealth" or "fingerprint bypass".
9. **Show backend ownership on the live projects.** Fahim was the AI *and* backend developer on GoCustify, Casezys, RightRoute, RatedDocs and Ta Pass (`fahim_role` in the database). For backend or full AI-engineer roles, head the section `Live Projects (AI & Backend Developer)` and give projects explicit backend bullets. Never create mixed sections such as "Open Source & Backend Systems".

---

## 3. Formatting Rules (Zero Tolerance)

1. **Strictly 1 A4 page**, with clearance between 17pt and 60pt (sweet spot 25-45pt, about 93-97% fill).
   - Clearance over 60pt: add a **real** project from the database (e.g. Ta Pass, Daily Storybook AI) or expand a bullet with real detail.
   - Spills onto 2 pages: remove orphan lines (bullets that wrap by 1-3 words) before cutting content.
2. **Zero long dashes:** never use `--`, `---`, em dashes (`—`) or en dashes (`–`) in `.tex` or markdown. Always use a spaced hyphen ` - `.
3. **Escape every `&` in prose as `\&`.** An unescaped `&` silently disappears from the PDF (this broke JOB-011 to 019). Also escape `%` as `\%`, `<` as `$<$` and `>` as `$>$`.
4. **Clean domain-style links, never `[link]`:**
   - Header: `fahimsarker.netlify.app`, `github.com/fahiiim`, `linkedin.com/in/fahim153`, `fahimsarker0805@gmail.com`.
   - Live projects: `gocustify.com`, `rateddocs.com`, `getrightroute.app`, `casezys.com`, `apps.apple.com` (Ta Pass).
   - Open source: `huggingface.co`, `pypi.org`, `neurogebra.readthedocs.io`, `github.com`.
5. **No `github.com` links inside `Live Projects`.** Other sections may use them.
6. **Single-line project headers:** `\textbf{Name - Subtitle} \hfill \href{...}{domain}` must render on one line.

---

## 4. Structure That Passes the 7-Second Scan

Recruiters read the top third most. Tailor it hardest.

1. **Header:**
   - Name.
   - A one-line headline using the JD's role title and its top 2-3 keywords.
   - `Dhaka, Bangladesh - Open to Remote or Onsite | email | phone`. Fahim takes both remote and onsite work: state the mode(s) the job offers, and add relocation (see `candidate.relocation_pref`) only for jobs abroad.
   - Links.
2. **Summary (3-4 lines):**
   - role + "since 2023";
   - the SparkTech scale (20+ production systems, 3-4 engineer team, promoted within 10 months);
   - freelance years;
   - the 1-2 strongest proofs **for this JD**.
   - No fluff ("deep expertise", "expert in", "passionate").
3. **Skills (3-4 lines):** grouped and JD-ordered, `skills_verified` only. Each line should fit on one line.
4. **Experience, in this order:**
   - SparkTech (3 bullets; rewrite the first two around the JD's top keywords using real evidence);
   - bdCalling Academy (1 bullet);
   - Freelance (1 bullet).
   - Never place the part-time instructor role above SparkTech.
5. **Projects:** `Live Projects` and `Open Source Contributions` / `Open Source & Research`. Put first whichever section holds the strongest evidence for the JD; for ML research roles that is TypoFormer.
6. **Education**, then **Certifications & Awards.** The rover result goes here: `6th Worldwide, 1st in Asia, Anatolian Rover Challenge 2026 - GUB Mars Rover Team (C/C++ & Python telemetry)`. This avoids the clash between the Aug 2025 role end date and the 2026 result. For C++/robotics/low-latency roles, the rover may also appear as an experience entry dated May 2024 - Aug 2025.

### Project selection by role type (verified evidence only)

- **Voice / telephony / conversational AI:** GoCustify (Telnyx SIP/VoIP dual WebSocket bridging, 8 kHz G.711 mu-law, IVR with early DTMF barge-in, sentence-level TTS chunking), plus Casezys and RightRoute.
- **LLM / RAG / AI Engineer:** Casezys, RightRoute, GoCustify (SmartFlow), Ta Pass, plus TypoFormer and NeuroGebra. Base on JOB-031.
- **Applied ML / CV / recommender / fraud:** RatedDocs (fraud review classifier, recommender, CV smile preview, `<120ms` FastAPI), RightRoute, the Swin + Grad-CAM thesis (medical imaging), TypoFormer. Base on JOB-032.
- **ML research / inference optimization:** TypoFormer (94M params; RoPE, GQA, SwiGLU, RMSNorm; 9.97ms CPU, 3.8x, ~70% RAM; ONNX + INT8), NeuroGebra (15k+ downloads), the thesis.
- **Full-stack / dashboards / SaaS:** GoCustify frontend stack (React, TypeScript, Tailwind, Vite, Zustand, Recharts/Ant Design, Stripe, Vitest/Playwright), RatedDocs, RightRoute.
- **Backend / distributed / async:** Daily Storybook AI (FastAPI + dead-lettered SQS, ECS, S3, Bedrock, `<120ms`), RightRoute, Ta Pass (Pytest in CI/CD), RatedDocs.
- **Systems / C++ / robotics / Linux:** GUB Mars Rover (C/C++ and Python telemetry, POSIX sockets, sensor fusion, control loops) as an experience entry, plus TypoFormer.

---

## 5. LaTeX Skeleton & `jd.md` Format

```latex
\documentclass[9.5pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
% ATS: disable fi/fl ligatures so the PDF text reads "workflows", not a single ligature glyph
\usepackage{iftex}
\ifPDFTeX\input{glyphtounicode}\pdfgentounicode=1\fi
\ifXeTeX\usepackage{fontspec}\setmainfont{lmroman10-regular.otf}[BoldFont=lmroman10-bold.otf, ItalicFont=lmroman10-italic.otf, BoldItalicFont=lmroman10-bolditalic.otf, Ligatures=NoCommon]\fi
\usepackage[a4paper,left=0.45in,right=0.45in,top=0.23in,bottom=0.23in]{geometry}
\usepackage{hyperref}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{xcolor}
\pagestyle{empty}
\urlstyle{same}
\hypersetup{colorlinks=true, linkcolor=black, urlcolor=blue!70!black}
\titleformat{\section}{\large\bfseries\uppercase}{}{0em}{}[\titlerule]
\titlespacing*{\section}{0pt}{1.8pt}{1.0pt}
\setlist[itemize]{noitemsep, topsep=0.4pt, partopsep=0pt, parsep=0.15pt, leftmargin=10pt}
```

`jd.md`:

```markdown
# <Company> - <Job Title>
Source: <URL> (saved <date>)

## Must-have
- Python
- FastAPI | Flask          <- alternatives separated by |; matched case-insensitively against the PDF text
- 3+ years experience      <- the verifier reports coverage; years are judged in evaluation.md

## Nice-to-have
- Kubernetes

## Original post
<verbatim job post>
```

---

## 6. Step-by-Step Playbook

1. **Analyze the job post.**
   - Save it to `jd.md` with the must-have and nice-to-have lists.
   - Note application rules: subject-line formats, cover letter, rate card, form questions, hidden honeypot fields (leave those blank).
2. **Map evidence.** For each must-have, find the database project that proves it. List the gaps honestly. Check `open_questions_for_fahim`; if one of them would change this CV (e.g. a model metric for an ML role), ask the user before writing.
3. **Write `resume.tex`.**
   - Start from JOB-031 or JOB-032.
   - Use Google XYZ bullets (accomplished X, measured by Y, by doing Z) with JD keywords first, using real evidence only.
   - **Write like a person, not a model** (Fahim's rule, 19 Dec 2026). Recruiters discount text that reads as AI-written:
     - Vary the opening verbs (Developed, Designed, Wrote, Set up, Implemented, Created, Lead, Teach); never start most bullets with "Built".
     - Do not force every bullet into the same "X, so that Y" shape or a colon template ("Built the AI layer: ...").
     - Avoid "leveraged", "spearheaded", "robust", "seamless", "cutting-edge", "end-to-end" stacked with "scalable, production-ready".
     - Use plain, concrete wording ("TTS sent sentence by sentence so callers hear a reply sooner"). The summary may use "I".
     - Keep the keywords anyway: the JD's exact terms must still appear as plain text (ATS), just inside natural sentences.
     - Before finishing, run `pdftotext resume.pdf -` and read it once as a recruiter would.
4. **Compile and verify:**
   ```bash
   python tools/verify_cv.py tailored_cvs/JOB-XXX_Company
   ```
   - It compiles (pdflatex twice, or tectonic), then checks: 1 page, clearance, long dashes, unescaped `&`, PDF `&` count, single-line headers, no GitHub links in Live Projects, banned phrases, unverified tools, years claims, Freelance shown, JD must-have coverage.
   - It renders `resume.png` at 300 DPI and removes `.aux`, `.log` and `.out` files.
   - **Iterate until it prints `[PASS]`.** Warnings must be resolved or explained in `evaluation.md`.
5. **Write `evaluation.md`** using the 7-part rubric:

   | Criterion | Points |
   |:-|:-:|
   | JD Alignment | 25 |
   | Experience | 20 |
   | Skills | 15 |
   | Impact | 15 |
   | ATS | 10 |
   | Readability | 10 |
   | LaTeX Design | 5 |

   - Every row names the JD line and the CV line it matches.
   - Missing must-haves are listed explicitly.
   - **A CV with any missing must-have scores at most 85.** A seniority gap (e.g. the JD asks for 5+ years) is scored honestly.
   - Never write "Perfect Match" or "Missing: None" unless the verifier's JD coverage is complete.
   - End with a "To reach 90+" list of the facts Fahim could supply.
6. **Sync trackers.** Update the README row and both JSON files with the verifier's clearance and chars values. Delete any temporary root-level `.py` helper scripts; `tools/verify_cv.py` is permanent.
7. **Final response:**
   - the tailoring strategy;
   - the verifier result (pages, % fill, pt clearance, JD coverage);
   - the honest score and the main gaps;
   - clickable Markdown links to every artifact.
