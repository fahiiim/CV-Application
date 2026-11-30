# AGENTS.md - Autonomous 100/100 Tailored CV Factory Guide

This repository builds recruiter-ready, ATS-perfect, **strictly 1-page A4 LaTeX CVs** for **Md. Fahim Sarker Mridul**.
When the user pastes a job post (with optional special instructions), follow this exact end-to-end workflow and enforce every constraint below without exception.

---

## 1. Repository Map & Single Source of Truth

- **`master_evidence_database.json`**: Single source of truth for all verified experience, projects, metrics, education, certifications, URLs, and honors. **Never fabricate metrics, dates, employers, or skills.** If the user shares new factual project details or roles in the prompt, update `master_evidence_database.json` first.
- **`tailored_cvs/JOB-XXX_<Company_Or_Role>/`**: Each job gets its own sequential directory (inspect `tailored_cvs/` to get the next `JOB-XXX` number, e.g., `JOB-028_...`).
  - Required files per folder:
    1. `resume.tex` (Compilable LaTeX source)
    2. `resume.pdf` (Compiled 1-page A4 PDF via `pdflatex`)
    3. `resume.png` (300 DPI PNG visual render generated via PyMuPDF)
    4. `evaluation.md` (100-point senior recruiter rubric & requirement-to-evidence audit)
  - Conditional extras (generate whenever the job post asks for them):
    - `cover_letter.md` (if a cover letter is requested)
    - `application_email.md` (if applying via email, matching any mandatory `Subject:` rule strictly)
    - `rate_card.tex` / `rate_card.pdf` / `rate_card.png` (if a contract rate card is requested)
- **Trackers to keep in sync after every new CV:**
  - `tailored_cvs/README.md` (increment total count and append row to summary table)
  - `generation_results.json` & `updated_generation_results.json` (append/update `{id, company, title, url, score, chars, clearance}`)

---

## 2. Hard Formatting & Content Rules (Zero Tolerance)

1. **Strictly 1 A4 Page:** `len(pymupdf.open("resume.pdf")) == 1`. Never allow a 2nd page spillover.
2. **Page Fill & Clearance Target:**
   - Fill **93%–97%** of the single A4 page (`clearance = page.rect.height - max_word_y` between **17pt and 60pt**, ideal sweet spot **25pt–45pt**).
   - If `clearance > 65pt`, expand relevant bullets or add a matching project entry. If `pages > 1`, tighten bullet wrapping (e.g., 1 crisp 2-line bullet instead of 2 bullets on secondary projects) and recompile.
3. **Zero Long Dashes:** Never use `--`, `---`, em-dashes (`—`), or en-dashes (`–`) in any `.tex` file or markdown output. Always use a single spaced hyphen ` - ` (e.g., `Sept 2025 - Present`, `RightRoute - Automated Extraction`).
4. **Clean Domain-Style Hyperlinks (Never Generic `[link]` Text):**
   - Header: `fahimsarker.netlify.app`, `github.com/fahiiim`, `linkedin.com/in/fahim153`, `fahimsarker0805@gmail.com`.
   - Live Projects: `gocustify.com`, `rateddocs.com`, `getrightroute.app`, `casezys.com`, `apps.apple.com` (Ta Pass).
   - Open Source Contributions: `huggingface.co`, `github.com`, `pypi.org`, `neurogebra.readthedocs.io`.
5. **Zero GitHub Code Links in `Live Projects`:** Never place `github.com` links inside the `Live Projects` section—only display clean live production domains. (Open Source Contributions retain Hugging Face / PyPI / ReadTheDocs / GitHub links).
6. **Single-Line Project Headers:** Every project header + `\hfill \href{...}{domain}` MUST render on **one visual horizontal line**. Verify with PyMuPDF word `y`-coordinates.
7. **Retired Project Rule:** **Do NOT feature `Neutron`** in new CVs. Use **`RatedDocs`** (`rateddocs.com`) or **`GoCustify`** (`gocustify.com`) instead alongside `RightRoute` and `Casezys`.
8. **Zero Recruiter Red Flags:** Never use compliance-risk terms like `"anti-bot evasion"`, `"stealth"`, or `"fingerprint bypass"`. Frame everything in clean engineering terminology.
9. **LaTeX Escaping:** Escape all prose `&` -> `\&`, `%` -> `\%`, `<` -> `$<$`, `>` -> `$>$`. Remove temporary `.aux`, `.log`, `.out` files after running `pdflatex` (always run 2 passes).

---

## 3. Candidate Verified Portfolio & Tailoring Matrix

Select the subset of verified experience and projects that score **100/100** against the target JD:

- **Core Experience Timeline (Verified):**
  - **SparkTech Agency** (`Sept 2025 - Present`) - Mid-Level Software & AI Systems Engineer (leads 4-engineer team shipping **20+ production AI/web/backend systems**, automated CI evaluation harnesses, **40%** faster deployments via multi-stage Docker & AWS/CI-CD).
  - **bdCalling Academy** (`Nov 2026 - Present`) - Machine Learning Instructor (Part-Time; teaches supervised/unsupervised ML, forecasting, PyTorch/TensorFlow, SQL pipelines, FastAPI/Docker deployment). Include when applying for ML/AI roles needing mentoring, communication, or 2+ yrs depth.
  - **GUB Mars Rover Team** (`May 2024 - Aug 2025`) - Software Engineer (low-latency **C/C++ and Python** telemetry, Unix/POSIX sockets, sensor fusion, real-time control loops -> **6th Worldwide, 1st in Asia** at 2026 Anatolian Rover Challenge). Essential for systems, C++, robotics, networking, Linux, and low-latency roles.
  - **Freelance AI & Software Engineer** (`Jan 2023 - Jun 2025`) - End-to-end client ML/NLP, SQL ETL, classification/forecasting, and FastAPI/Flask APIs. Include whenever the role requires **2+ or 3+ years** experience.

- **Flagship Project Selection by Role Type:**
  - **Voice / Telephony / Conversational AI:** **GoCustify** (Telnyx SIP/VoIP dual WebSocket bridging, 8 kHz G.711 mu-law audio streaming, `IVREngine` with early DTMF barge-in, sentence TTS chunking for low TTFA, call disposition analytics) + **Casezys** + **RightRoute**.
  - **Full-Stack / Frontend / Dashboards / Automation SaaS:** **GoCustify** (React 18/19, TypeScript, Tailwind CSS, Vite, Zustand, Recharts/Chart.js/Ant Design admin dashboards, RBAC auth, PostgreSQL migrations, Stripe/Calendar/webhook automation, Vitest/Playwright) + **RightRoute** + **RatedDocs** + **Casezys**.
  - **Applied ML / Recommender / Fraud Detection / Vision / OCR:** **RatedDocs** (`rateddocs.com` - ML fraud review detection classifier, personalized clinic recommendation system, computer vision smile preview, 6-step statutory audit, FastAPI `<120ms`) + **RightRoute** (`getrightroute.app` - AWS Textract OCR, **99%** precision, async SQS/ECS/S3) + **Swin Transformer + Grad-CAM XAI Thesis**.
  - **ML Research / Low-Latency Inference / Numerical Computing / Distributed Systems:** **TypoFormer** (`huggingface.co/fahiiim/TypoFormer` - 94M-param PyTorch Transformer from scratch, **9.97ms** CPU inference, **3.8x** speedup, **~70%** RAM reduction via ONNX Runtime graph fusion + INT8 quantization) + **NeuroGebra** (`pypi.org/project/neurogebra/` - symbolic-neural computational graphs, **9,000+** researchers/engineers) + **RightRoute** dual serving/offline pipeline + **Casezys** FAISS retrieval.

---

## 4. Proven LaTeX Skeleton (`resume.tex`)

```latex
\documentclass[9.5pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[a4paper,left=0.45in,right=0.45in,top=0.23in,bottom=0.23in]{geometry}
\usepackage{hyperref}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{xcolor}

\pagestyle{empty}
\urlstyle{same}

\hypersetup{
    colorlinks=true,
    linkcolor=black,
    urlcolor=blue!70!black
}

\titleformat{\section}
  {\large\bfseries\uppercase}
  {}{0em}
  {}[\titlerule]

\titlespacing*{\section}
  {0pt}{1.8pt}{1.0pt}

\setlist[itemize]{
  noitemsep,
  topsep=0.4pt,
  partopsep=0pt,
  parsep=0.15pt,
  leftmargin=10pt
}
```
*(Slightly adjust `top`/`bottom` between `0.22in` and `0.24in` or toggle 1 vs 2 bullets on secondary projects to lock `clearance` in the `25pt–45pt` sweet spot on 1 page).*

---

## 5. Step-by-Step Execution Playbook

1. **Analyze the Job Post:**
   - Extract exact role focus, mandatory vs. preferred skills, application portal rules (e.g., strict email subject format, rate card requirement, cover letter, or online form questions).
   - If the user provides an application form URL, fetch it carefully to catch specific prompts (or hidden honeypot fields that must stay blank).
2. **Determine Next Folder & Tailor Content:**
   - Check `tailored_cvs/` for the latest `JOB-XXX` ID and create `tailored_cvs/JOB-<NEXT>_<Company>/`.
   - Write every bullet in **Google XYZ style** (*Accomplished X as measured by Y, by doing Z*), frontloading keywords matching the JD.
3. **Compile & Verify Automatically (Python + PyMuPDF):**
   - On Windows PowerShell, **write a `.py` build/verification script rather than multi-line inline `python -c`**, and chain cleanup using `; if ($?) { ... }` (PowerShell 5.1 does not support `&&`).
   - Run `pdflatex -interaction=nonstopmode -output-directory=<dir> <dir>/resume.tex` **twice**.
   - Assert via `pymupdf`:
     - `len(doc) == 1`
     - `17.0 <= clearance <= 60.0` (target `25pt–45pt`, `>92%` fill)
     - Single-line project header `y`-coordinates (no wrapped titles)
     - Regex `r"--|---|—|–"` returns zero matches in `resume.tex`
     - `"github"` is absent from `\section*{Live Projects}`
   - Render `resume.png` at `300` DPI and delete `.aux`, `.log`, `.out`.
4. **Write `evaluation.md` (and any requested `cover_letter.md` / `application_email.md` / `rate_card.pdf`):**
   - Score honestly out of 100 across the 7-part recruiter rubric (JD Alignment 25, Experience 20, Skills 15, Impact 15, ATS 10, Readability 10, LaTeX Design 5) and flag any external gaps honestly (e.g., visa sponsorship constraints or strict subject-line rules).
5. **Sync Repo Trackers & Clean Up:**
   - Update `tailored_cvs/README.md`, `generation_results.json`, and `updated_generation_results.json`.
   - Delete any temporary root-level `.py` helper scripts before concluding.
6. **Final Response Format:**
   - Summarize the tailoring strategy, state the verified metrics (page count, `%` fill, `pt` clearance), and link every created artifact with clickable `file:///...` Markdown links using forward slashes.
