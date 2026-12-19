# CV Evaluation: JOB-036 Techjays - Senior AI Engineer

**Target:** Techjays, Senior AI Engineer (remote, Bangladesh hours). LLM apps, RAG, agentic workflows, vector search, backend (REST, WebSockets, caching, queues), AWS/GCP/Azure, Docker, Linux, CI/CD, SQL/NoSQL databases, 5-8 years.
**Built:** 19 Dec 2026 from the JOB-031 AI Engineer master, under the evidence-first rules in `AGENTS.md`.
**Apply via:** the application form at https://lnkd.in/drEHFy4x (no cover letter or subject line requested).

## 1. Honest score: 85/100

This is the honest maximum for this post. It asks for 5-8 years; Fahim's paid work starts in Jan 2023 (about 4 years including freelance, about 15 months full-time). Under `AGENTS.md` a CV with a missing must-have scores at most 85. Every other must-have is matched by real evidence on the page (verifier: 17/18).

| Criterion | Weight | Score | JD line -> CV line |
|:-|:-:|:-:|:-|
| JD alignment | 25 | 23 | "LLM-powered applications, RAG pipelines, agentic workflows" -> headline, summary, Casezys (FAISS + LangChain RAG behind FastAPI), GoCustify SmartFlow (agentic workflow turning caller speech into CRM actions). "Vector search (Pinecone, ChromaDB, etc.)" -> FAISS vector search. "RESTful APIs, WebSockets, caching, queuing" -> role-based REST APIs (GoCustify), Telnyx calls bridged over two WebSockets, Redis and background queues (RatedDocs), async SQS/ECS/S3 workers (RightRoute). "AWS, Docker, Linux, CI/CD" -> SparkTech 40% deployment bullet, AWS skills line, rover Linux telemetry. "PostgreSQL" -> GoCustify migrations, RatedDocs. "Low-latency" -> API latency under 120ms (RatedDocs), 9.97ms inference (TypoFormer). "Ownership from experimentation to production" -> SparkTech bullet 1 ("from first prototype to deployment"). **Not matched by name:** Pinecone/ChromaDB, MySQL/MongoDB, GCP/Azure (the post accepts alternatives; FAISS, PostgreSQL and AWS are shown). |
| Experience | 20 | 13 | **Seniority gap:** 5-8 years asked; the page honestly shows Freelance Jan 2023 - Jun 2025 plus SparkTech Sept 2025 - present (promoted in 10 months, leads 3-4 engineers, 20+ production systems). |
| Skills | 15 | 14 | Six grouped skill lines, each on one line, 50+ tools, all from `skills_verified` and backed by a project or bullet. "Data structures & algorithms" is backed by the HackerRank Software Engineer certificate. |
| Impact | 15 | 12 | 20+ systems, 40% faster deployments, 99% extraction accuracy, API latency under 120ms, 9.97ms / 3.8x inference, 15k+ PyPI downloads. **Missing:** an LLM-quality number (retrieval recall@k, answer accuracy) and a business outcome. |
| ATS | 10 | 9 | Single column, standard headings, JD terms as plain text. Ligatures are disabled, so "workflows", "certified" and "verification" extract as normal letters (checked with `pdftotext`). The headline says "AI Engineer", not "Senior AI Engineer" (role held is Mid-Level). |
| Readability | 10 | 9 | Plain, varied wording (no "Built ..." on every bullet, no buzzwords); the top third gives role, scale, promotion and freelance years in 3 lines. |
| LaTeX design | 5 | 5 | 1 page A4, 40.5pt clearance (95.2% fill), single-line headers, no long dashes, all `&` rendered. |

## 2. Tailoring decisions

- Headline mirrors the post: "AI Engineer | LLM Applications, RAG Pipelines, Agentic Workflows | Python, FastAPI, AWS".
- Header says "Open to Remote or Onsite" (Fahim takes both; this post is remote).
- Skills: six one-line groups ordered by the JD (LLMs & RAG, Backend, Cloud & DevOps, Data & ML, Testing & MLOps, Voice & Frontend), verified tools only.
- Live Projects is headed "Live Projects (AI & Backend Developer)": Fahim built both the AI and the backend on every live project (recorded as `fahim_role` in the database). GoCustify and RatedDocs each have a separate backend bullet.
- Open Source Contributions holds only TypoFormer and NeuroGebra (an ML framework). Daily Storybook AI was dropped: no live URL, and its GitHub link is not allowed in Live Projects.
- Wording rewritten to read like a person wrote it: varied verbs, concrete detail ("TTS sent sentence by sentence so callers hear a reply sooner"), first person in the summary.

## 3. What was deliberately not added (would be faking)

- Pinecone, ChromaDB, MySQL, MongoDB, GCP, Azure, LangGraph, Celery: not in `skills_verified`.
- "Senior" in the headline, or any "5+ years" claim.
- "Redis caching": Redis is verified on RatedDocs, but the database does not say it was used as a cache.

## 4. To reach 90+ (needs input from Fahim)

1. Confirm any of these you have really used, with the project: **Pinecone / ChromaDB / pgvector**, **MongoDB / MySQL**, **LangGraph or tool calling**, **Celery**, **GCP**.
2. Confirm what Redis did on RatedDocs (cache, rate limiting, queue broker) so "caching" can be named.
3. One LLM-quality metric (e.g. Casezys retrieval recall@k) and one business outcome (users, documents per day, hours saved).
4. The years gap cannot be fixed on paper. In the application form, lead with "20+ production AI systems" and the promotion within 10 months.

## 5. Verification

- [x] `python tools/verify_cv.py tailored_cvs/JOB-036_Techjays` -> PASS: 1 page, 40.5pt clearance, 95.2% fill, JD coverage 17/18 (missing: 5-8 years)
- [x] No banned phrases, no unverified tools, no years claim, Freelance shown, no ligature glyphs
- [x] No github.com links in Live Projects; all project headers on one line
- [x] Compiled with Tectonic 0.17.0; PNG rendered at 300 DPI
