# CV Evaluation: JOB-032 Machine Learning Engineer (Master)

**Target:** a typical 2026 mid-level ML Engineer posting (model development and evaluation, deep learning, optimization and serving, data pipelines, MLOps, 2-4 years).
**Rebuilt:** 19 Dec 2026 under the rules in `CV_AUDIT_AND_PLAN.md`. The previous version self-scored 100; an independent audit re-scored it at 58.

## 1. Honest score: 79/100

| Criterion | Weight | Score | Evidence on the page / what is missing |
|:-|:-:|:-:|:-|
| JD alignment | 25 | 19 | Strong on deep learning, optimization and serving: TypoFormer (architecture named), INT8/ONNX, Swin and Grad-CAM thesis, fraud and recommendation models (RatedDocs). **Missing:** scikit-learn/pandas, a model registry, Spark/Airflow, drift monitoring. |
| Experience | 20 | 15 | Full-time since Sept 2025 with a promotion, plus 2.5 years freelance ML and ML teaching. Full-time tenure is still about 15 months. |
| Skills | 15 | 12 | Every listed tool is backed. Removed MLflow, A/B evaluation, drift monitoring, Data Leakage Prevention and other unverified items. |
| Impact | 15 | 10 | 9.97ms / 3.8x / ~70% RAM, 99% extraction accuracy, 40% faster deploys, 15k+ downloads. **Missing:** any model-quality metric (precision/recall, F1, AUC, NDCG). This is the biggest gap for an ML CV. |
| ATS | 10 | 9 | Standard headings; ML keywords in headline, summary and skills. |
| Readability | 10 | 9 | The summary leads with the three strongest ML proofs. Open Source & Research is placed above Live Projects because TypoFormer is the best ML evidence. |
| LaTeX design | 5 | 5 | 1 page, 43.3pt clearance (94.9% fill), headers on one line. |

## 2. Changes from the previous version

- Removed the unverified MLOps claims: "MLflow", "offline/online A/B evaluation, drift monitoring, and automated CI/CD retraining", rover "time-series anomaly detection", "large messy client SQL datasets".
- Removed "3+ years". The timeline now shows the dates and lets the reader count.
- Moved the thesis out of Live Projects into Open Source & Research. Its domain is "medical image classification", as recorded in the database.
- Added TypoFormer architecture details (RoPE, GQA, SwiGLU, RMSNorm). These are verified from its public Hugging Face model tags.
- NeuroGebra now shows 15k+ PyPI downloads (pepy.tech) instead of "9,000+ researchers".
- Applied the same title, team-size and rover fixes as JOB-031.

## 3. To reach 90+ (needs input from Fahim)

1. **Model metrics:** precision/recall or F1 for the RatedDocs fraud classifier, any recommender metric, and the TypoFormer correction accuracy.
2. Confirm scikit-learn / pandas / NumPy and any MLflow or Airflow use, with the project for each.
3. One freelance project with data size and result (for example, "forecast MAPE 8% on 3 years of sales data").

## 4. Verification

- [x] 1 page, A4; clearance 43.3pt
- [x] All 5 project headers on one line
- [x] No long dashes or banned claims; no github.com links in Live Projects
- [x] All 13 `&` in the source appear in the PDF text
- [x] Tectonic 0.17.0; PNG at 300 DPI
- [x] No ligature glyphs in the PDF text (ATS-safe; 19 Dec 2026 template fix)
