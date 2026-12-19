# CV Evaluation: JOB-031 AI Engineer (Master)

**Target:** a typical 2026 mid-level AI Engineer posting (LLM applications, RAG, agents/tool use, evaluation, Python/FastAPI, cloud, 2-4 years).
**Rebuilt:** 19 Dec 2026 under the rules in `CV_AUDIT_AND_PLAN.md`. The previous version self-scored 100; an independent audit re-scored it at 64.

## 1. Honest score: 83/100

| Criterion | Weight | Score | Evidence on the page / what is missing |
|:-|:-:|:-:|:-|
| JD alignment | 25 | 21 | LLM apps, RAG (Casezys), voice AI (GoCustify), document AI (RightRoute) and CI eval gates are all backed by a project. **Missing:** agent frameworks (LangGraph etc.), fine-tuning, LLM observability tooling. |
| Experience | 20 | 15 | Sept 2025 - now full-time, with a promotion in 10 months, plus 2.5 years freelance (Jan 2023 - Jun 2025), now shown. Full-time tenure is still about 15 months, and agency work is judged below product-company work. |
| Skills | 15 | 13 | Every listed tool appears in a bullet or project. Removed unverified ones: LangGraph, Langfuse, Qdrant, pgvector, Anthropic/Gemini, Lambda. |
| Impact | 15 | 11 | 20+ systems, 40% faster deploys, 99% extraction accuracy, 9.97ms / 3.8x, 15k+ PyPI downloads. **Missing:** LLM-quality numbers (answer accuracy, retrieval recall, time-to-first-audio in ms) and business outcomes. |
| ATS | 10 | 9 | Single column, standard headings, keywords in headline, summary and first job. |
| Readability | 10 | 9 | Top third states role, years and scale in 3 lines. Removed absolute claims and the 2025/2026 rover date clash. |
| LaTeX design | 5 | 5 | 1 page, 42.3pt clearance (95.0% fill), headers on one line, no long dashes. |

## 2. Changes from the previous version

- Added Freelance (Jan 2023 - Jun 2025): the page now shows about 4 years instead of 15 months.
- Changed the title from "Mid-Level Software & AI Systems Engineer" to "Mid-Level AI Engineer (promoted from Junior AI Engineer, Jul 2026)".
- Removed "100% citation grounding", "sub-200ms retrieval", "<120ms latency SLAs" on LLM workflows, and every unverified skill.
- Replaced "adopted by 9,000+ engineers and researchers" with **15k+ PyPI downloads**, checked on pepy.tech on 19 Dec 2026.
- Moved the rover result to Awards, which removes the clash between the Aug 2025 end date and the 2026 result.
- Team size now reads "3-4 engineers", matching the database.
- Added Ta Pass (an App Store app; FastAPI and Pytest in CI/CD).

## 3. To reach 90+ (needs input from Fahim)

1. One LLM-quality metric: for example, Casezys retrieval recall@k on the eval set, or GoCustify time-to-first-audio in ms.
2. Confirm any agent framework, LLM observability or fine-tuning work you have actually done, with the project it was in.
3. A business outcome for one client system: users, documents per day, hours saved, or revenue.

## 4. Verification

- [x] 1 page, A4 (pdfinfo)
- [x] Clearance 42.3pt (target 25 - 45)
- [x] All 6 project headers on one line (pdftotext word y-coordinates)
- [x] No `--`, em or en dashes; no "100%" or "zero hallucination" claims
- [x] No github.com links in Live Projects
- [x] All 13 `&` in the source appear in the PDF text
- [x] Compiled with Tectonic 0.17.0 (two-pass equivalent); PNG rendered at 300 DPI
- [x] No ligature glyphs in the PDF text (ATS-safe; 19 Dec 2026 template fix)
