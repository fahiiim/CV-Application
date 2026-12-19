# CV Factory Audit & Improvement Plan (19 Dec 2026)

## 1. What this repo does

You paste a job post. The AI reads `AGENTS.md` and `master_evidence_database.json`, picks projects, writes a 1-page LaTeX CV in `tailored_cvs/JOB-XXX_*/`, compiles it, checks page fill, and writes an `evaluation.md` scoring itself out of 100. There are 35 CVs so far (JOB-001 to JOB-035).

The formatting side works well. All 35 CVs are 1 A4 page with clean links, no long dashes and no GitHub links in Live Projects. The content and scoring side has problems.

## 2. Verdict: are the CVs really 100/100?

**No.** Every `evaluation.md` gives 94 to 100. Three independent audits, one per batch of CVs, re-scored all 35 as a skeptical recruiter would.

| Batch | Self-score (avg) | Honest score (avg) | Range |
|:-|:-:|:-:|:-:|
| JOB-001 to 012 | 97 | 56 | 42 - 72 |
| JOB-013 to 024 | 100 | 60 | 45 - 72 |
| JOB-025 to 035 | 99 | 62 | 50 - 72 |

The honest scores are not low because you are weak. Your real evidence is strong: a 94M-parameter Transformer trained from scratch, 9.97ms CPU inference, live products, 15k PyPI downloads, a promotion in 10 months and 4 years of shipping. The scores are low because the CVs **hide some of that evidence and pad around it with claims that fall apart in an interview.** That is fixable, and the fix raises your interview rate.

## 3. Problems found, most damaging first

1. **Freelance experience is missing on 28 of 35 CVs.** The page then shows about 15 months of employment (Sept 2025 to now). Roles asking for 2+, 3+ or 5+ years screen you out at the first glance. JOB-016 and JOB-018 say "2.5+ years" while the page shows only 15 months, so the claim looks false.
2. **Skills invented to match each JD.** The audits found tools on the page with no evidence in your database: MLflow, Kubernetes, LangGraph, Langfuse, Qdrant, pgvector, Celery, Grafana, Node.js, ROS 2, TensorRT, YOLO, A/B testing, drift monitoring, NDCG/MRR and Gemini. ATS gets past them, but a technical interviewer asks one question and your credibility drops for the rest of the call.
3. **Absolute claims that experienced AI engineers don't believe:**
   - "100% answer relevance" or "zero hallucination" appears on 30 of 35 CVs.
   - "Adopted by 9,000+ researchers" appears on 34 of 35. The real, checkable number is **15k PyPI downloads** (pepy.tech). That is bigger, and it is a fact.
4. **Metrics moved between projects.** The database credits the SQS/ECS/S3 "<120ms" decoupling to Daily Storybook. Most CVs credit it to RightRoute. Rover latency figures such as "sub-15ms" and retrieval latencies such as "sub-45/50/200ms" were made up. JOB-020 renamed your medical-imaging thesis "Industrial Defect Inspection".
5. **Domain reframing to mirror the JD.** Examples: RatedDocs review fraud became "fintech fraud detection", and a CRM became "telecom streaming". Interviewers see through this.
6. **The same top third on every CV.** The three SparkTech bullets are almost word for word identical on all 35. Recruiters read the top third most, and it is the least tailored part.
7. **Timeline and title red flags:**
   - The rover role ends Aug 2025, but the result shown is from the 2026 challenge.
   - "Mid-Level" is used as part of a job title.
   - A 1-month part-time instructor role sits above the full-time job (JOB-033 to 035).
   - "Senior" headlines over a mid-level title (JOB-005, 006).
8. **Broken rendering missed by the checks.** In JOB-011 and JOB-012 an unescaped `&` drops out of the PDF. The headline reads "Async Pipelines LLM Integration".
9. **Self-evaluation is not a real check.** The JOB-011 to 019 evaluations are a template with the company name swapped. They mark "Missing: None" every time and cite Neutron and a URL that does not exist. Only 10 of 35 JDs are saved in the repo, so nothing can be re-checked later.

**Root cause:** the database stores some implausible claims as fact, `AGENTS.md` asserts details the database doesn't have, and nothing checks the claims on a CV against the evidence. Each new CV copies the same flaws.

## 4. The plan (new rules for every future CV)

### A. Evidence first
1. Fix `master_evidence_database.json`:
   - Remove "100% relevance / zero hallucination".
   - Change "9,000+ researchers" to "15k+ PyPI downloads".
   - Add the GoCustify telephony details and RightRoute SQS/ECS that only exist in `AGENTS.md`.
   - Add a `skills_verified` list: only tools you have actually used, each linked to a project.
2. **No tool on the page without a bullet or project behind it.** If a JD must-have is missing, the evaluation says so. The CV does not invent it.
3. Every metric stays on the project it came from.

### B. Structure that passes the 7-second scan
4. **Always show Freelance (Jan 2023 - Jun 2025).** It turns 15 months into 4 years of shipping.
5. SparkTech shows the promotion: "Mid-Level AI Engineer (promoted from Junior AI Engineer, Jul 2026)". A promotion in 10 months is a strong signal, and it replaces "Mid-Level" as a title.
6. Order: SparkTech, bdCalling, Freelance. The rover result moves to Awards, which fixes the 2025/2026 date clash and frees space.
7. Rewrite the top third for each JD: the headline, the 3-line summary and the **first two SparkTech bullets** must use the JD's top 3 keywords with real evidence.
8. Add a "Remote (GMT+6) / Open to relocation" line to the header for international roles.

### C. Honest scoring that can be checked
9. Save the JD as `jd.md` in each job folder.
10. A verification script (`tools/verify_cv.py`) runs on every CV. It checks:
    - pages == 1 and clearance between 17 and 60pt;
    - the PDF text contains every `&` from the headline (catches the rendering bug);
    - no banned phrases ("100%", "zero hallucination", "9,000+ researchers", "Mid-Level" in a title);
    - every skill on the page is in `skills_verified`;
    - JD keyword coverage as a %.
11. `evaluation.md` keeps the 100-point rubric, but each row must name the JD line and the CV line it is matching. Missing must-haves are listed. **A CV with a missing must-have cannot score above 85.** Honest 85s get more interviews than fake 100s.

### D. What I need from you (this would raise scores the most)
- **Model metrics.** The ML CV has no accuracy, F1 or AUC numbers anywhere. Do you have the precision/recall for the RatedDocs fraud classifier, any recommender metric, or results from freelance models?
- **Tools you really used but the database doesn't show:** MLflow? LangGraph? Scikit-learn? Kubernetes? Each one you confirm, with a project, goes back in.
- **Was the rover software used at the 2026 challenge** after you left in Aug 2025? Were GoCustify, Casezys, RightRoute and RatedDocs built at SparkTech or as freelance work? (This decides whether they belong under SparkTech.)
- Your exact SparkTech job title as written on your contract or LinkedIn.

## 5. What I did now

Rebuilt the two master CVs, JOB-031 (AI Engineer) and JOB-032 (ML Engineer), under rules A to C, using only evidence from the database and `AGENTS.md`. Each `evaluation.md` contains the honest score and the gaps. The old versions are in git history (`git show HEAD:tailored_cvs/JOB-031_AI_Engineer_Master/resume.tex`).

**Plan approved and applied (19 Dec 2026):**
- `master_evidence_database.json`:
  - absolute claims removed;
  - NeuroGebra metric replaced with 15k+ PyPI downloads;
  - GoCustify and RightRoute details from `AGENTS.md` added;
  - new `skills_verified`, `skills_pending_confirmation` and `open_questions_for_fahim` sections.
- `cv_rules.json` + `tools/verify_cv.py`: automated checks for page fit, dashes, `&`, header lines, banned phrases, unverified tools, years claims, Freelance and JD coverage.
- `AGENTS.md` rewritten around these rules. JOB-031 and JOB-032 are now the reference CVs.
- `&` render bug fixed in **JOB-011 to JOB-019** (9 CVs, not 2 as first thought). All 9 were recompiled and are still 1 page.

**Verifier baseline across all 35 CVs:** 2 pass (the two masters). The other 33 still carry the old banned claims (33) and unverified tools (30), and 4 have clearance out of range. They are left as they were, as a record of what was sent. Rebuild any of them from JOB-031/032 if you reapply.
