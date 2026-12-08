# Research Methods & Scientific Integrity in AI — Doctoral Course Deliverables

**Author:** Nelly Victoria Salazar Mori  
**Program:** PhD in Deep Tech (*Doctorado en Tecnologías Profundas*) — Universidad Nacional Mayor de San Marcos (UNMSM)  
**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies  
**Instructor:** Dr. Loveleen Gaur  

---

## Research Topic

**Auditing Cross-Domain Robustness and Explanation Faithfulness (XAI) in Machine Learning Models for Psychological Stress Detection from Text**

### Core Research Question
> *To what extent do machine learning models for psychological stress detection from text preserve their predictive performance when transferred across thematic domains (Leave-One-Domain-Out), and how faithful are their post-hoc explanations to the models' actual decision mechanisms?*

### Rationale for the Topic Update
My initial project scope narrowed down to only two private companies, which was insufficient to build and validate a generalizable artifact applicable to other organizations. To maximize methodological rigor and open reproducibility for this course, I transitioned to an empirical audit on the peer-reviewed public benchmark **Dreaddit** (Turcan & McKeown, 2019; **3,553 labeled segments** from **2,929 unique Reddit posts** across five stress domains: *Abuse*, *Anxiety*, *Financial*, *PTSD*, and *Social*; 52.27% stress-positive).

> **Data Licensing & Ethics Note:** Raw Dreaddit CSV files are included in `05_Reproducible_Experiment/data/` solely under the original public academic dataset release (Turcan & McKeown, 2019; LOUHI 2019) to support code reproducibility; zero verbatim raw user posts appear in any report or slide deck.

---

## Deliverables Roadmap & Status

| # | Deliverable | Status | Primary Documents & Artifacts |
|---|---|---|---|
| **01** | **Research Topic, Question & Paradigm** | Completed | [PDF](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.pdf) · [DOCX](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.docx) |
| **02** | **Method-Fit Matrix** | Completed | [PDF](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.pdf) · [DOCX](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.docx) |
| **03** | **Research Protocol v1.0 & v2.0 (Post-Review Living Update)** | Completed (v2.0) | [v2.0 PDF](03_Research_Protocol/Deliverable_3_Research_Protocol_v2.0_Dreaddit_Nelly_Salazar.pdf) · [v2.0 DOCX](03_Research_Protocol/Deliverable_3_Research_Protocol_v2.0_Dreaddit_Nelly_Salazar.docx) · [v1.0 PDF](03_Research_Protocol/Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.pdf) |
| **04** | **PRISMA 2020 Mini-Review & Gap Analysis** | Completed | [PDF](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.pdf) · [DOCX](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.docx) · [PRISMA Diagram](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_2020_Diagram_Dreaddit.png) · [Screening Log (XLSX)](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.xlsx) · [CSV](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.csv) |
| **05** | **Reproducible Experiment (GroupSplit vs. LODO + Exploratory XAI)** | Completed | [PDF](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.pdf) · [DOCX](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.docx) · [Jupyter Notebook](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb) · [requirements.txt](05_Reproducible_Experiment/requirements.txt) · [Results JSON](05_Reproducible_Experiment/Deliverable_5_results.json) · [Fig 1](05_Reproducible_Experiment/Deliverable_5_Fig1_InDomain_vs_LODO.png) · [Fig 2](05_Reproducible_Experiment/Deliverable_5_Fig2_XAI_Faithfulness.png) |
| **06** | **Reproducibility Audit & Reviewer's Chair Self-Audit** | Completed | [PDF](06_Reproducibility_Audit/Deliverable_6_Reproducibility_Audit_Dreaddit_Nelly_Salazar.pdf) · [DOCX](06_Reproducibility_Audit/Deliverable_6_Reproducibility_Audit_Dreaddit_Nelly_Salazar.docx) |
| **07** | **Model Card, Datasheet, Bias Audit & Integrity Scorecard** | Completed | [PDF](07_Model_Card_Datasheet_Integrity/Deliverable_7_Model_Card_Datasheet_Integrity_Dreaddit_Nelly_Salazar.pdf) · [DOCX](07_Model_Card_Datasheet_Integrity/Deliverable_7_Model_Card_Datasheet_Integrity_Dreaddit_Nelly_Salazar.docx) |
| **08** | **Final Presentation (2-Line Snapshot + 200-Word Abstract + Backup)** | Completed | [Presentation PDF](08_Final_Presentation_Dec13/Presentacion_Final_Research_Methods_Nelly_Salazar.pdf) · [HTML](08_Final_Presentation_Dec13/Presentacion_Final_Research_Methods_Nelly_Salazar.html) |
| **09** | **Class Labs Portfolio (Sessions 11–14: DMP, Bias Audit, Ethics, Calibration)** | Completed | [S11 DMP](09_Class_Labs_Sessions_11_to_14/Session11_DMP_Dreaddit_Nelly_Salazar.pdf) · [S12 Bias Audit](09_Class_Labs_Sessions_11_to_14/Session12_Bias_Audit_Report_Adult_Nelly_Salazar.pdf) · [S13 Publication Ethics](09_Class_Labs_Sessions_11_to_14/Session13_Publication_Ethics_Nelly_Salazar.pdf) · [S14 Calibration](09_Class_Labs_Sessions_11_to_14/Session14_Calibration_Review_Nelly_Salazar.pdf) |

### Unit III — Weekly Workshop Deliverables

| Session | Deliverable | Status | Primary Documents & Artifacts |
|---|---|---|---|
| **Session 12** | **Algorithmic Bias Audit Report (UCI Adult Dataset — Before & After Mitigation)** | Completed | [PDF](Session_12_Bias_Audit_Workshop/Session12_Bias_Audit_Report_Adult_Nelly_Salazar.pdf) · [DOCX](Session_12_Bias_Audit_Workshop/Session12_Bias_Audit_Report_Adult_Nelly_Salazar.docx) · [Jupyter Notebook](Session_12_Bias_Audit_Workshop/Session12_Bias_Audit_Adult_Nelly_Salazar.ipynb) · [Before/After Figure](Session_12_Bias_Audit_Workshop/Session12_Adult_Before_After_Nelly.png) |
| **Session 13** | **Publication Ethics & Scientific Integrity (Retracted Paper Analysis + Signed Personal AI Use Policy + Prompt Log)** | Completed | [PDF](Session_13_Publication_Ethics/Session13_Publication_Ethics_Nelly_Salazar.pdf) · [DOCX](Session_13_Publication_Ethics/Session13_Publication_Ethics_Nelly_Salazar.docx) · [AI Prompt Log (`prompt_log.md`)](prompt_log.md) |

---

## Key Empirical Highlights (Deliverables 4 & 5)

1. **PRISMA 2020 Evidence Synthesis (Deliverable 4):** Screening across two open scholarly APIs (**Crossref** + **Europe PMC**, single reviewer, without dual-coder kappa) identified **21 tightly scoped, 100% Crossref-verified peer-reviewed studies** (after excluding 4 off-scope records at full-text eligibility); **none of the 21 studies identified in this search** jointly pair Leave-One-Domain-Out (LODO) stress tests with quantitative XAI faithfulness audits.
2. **Apples-to-Apples Cross-Domain Transfer (Deliverable 5 — Leak-Free `GroupShuffleSplit` by `post_id`):** Pooling official CSVs for internal `GroupShuffleSplit`/LODO comparison (`3,553` segments, `2,929` unique posts; dataset audit notes `21` duplicate texts and `35.4%` with annotator confidence `< 0.8`, retained unpruned; scores are internally comparable rather than directly comparable to Turcan & McKeown's original split). Comparing **per-domain mean In-Domain** vs. **per-domain mean LODO** via paired t-test (`df = 4`):
   - `TF-IDF + Logistic Regression`: Domain-Mean ID = **0.7331** (Pooled `0.7449`) → LODO = **0.7323 ± 0.0316** (**Paired Δ = `-0.08 pp`, 95% CI `[-3.4, +3.2] pp`, `t = -0.071, p = 0.947`**).
   - `TF-IDF + Linear SVM`: Domain-Mean ID = **0.7277** (Pooled `0.7389`) → LODO = **0.7297 ± 0.0290** (**Paired Δ = `+0.20 pp`, `t = +0.224, p = 0.833`**).
   - `TF-IDF + SVD + MLP`: Domain-Mean ID = **0.7279** (Pooled `0.7375`) → LODO = **0.7111 ± 0.0284** (**Paired Δ = `-1.69 pp`, `t = -1.646, p = 0.175`**; *sensitive to NumPy/BLAS environment builds*).
   - **Takeaway:** No statistically significant aggregate drop was detected across the five domains (with `df = 4`, statistical power is low and CIs are wider than the 2 pp threshold, so non-significance does not imply statistical equivalence). Under Deliverable 2's falsifiability criterion (requiring drops `< 2 pp` across *all five* domains), the vulnerability hypothesis is **not refuted**: **Social** (`~132` test segments per in-domain split, SD ≈ `0.043` across seeds) shows a **consistent directional drop in both linear models** (`LogReg -4.13 pp`, `SVM -2.26 pp`), while `SVD+MLP` drops `-5.55 pp` in this environment (varying across NumPy/BLAS builds; 20-seed averaging is scheduled for Deliverable 6).
3. **Ablation Study (`TF-IDF + LogReg`, LODO):** Stronger L2 regularization (`C=0.25`) produced the largest drop in LODO **Macro-F1** (`0.7323 → 0.7101`, `-2.21 pp`), whereas removing English stopwords caused the largest drop in LODO **AUROC** (`0.8286 → 0.8055`, `-2.31 pp`) and the second-largest drop in Macro-F1 (`-1.71 pp`).
4. **Exploratory XAI Faithfulness Audit (ERASER at `k = 20%`, seed `42`):**
   - `LogReg` (linear weights): Per-sample confidence-normalized Comprehensiveness (`Comp / p_orig`) stays flat (`0.4172` `[0.409, 0.425]` ID → `0.4258` `[0.422, 0.429]` LODO; `p_orig: 0.6601 → 0.6522`).
   - `SVD + MLP` (leave-one-token-out occlusion, `n = 120` ID / `n = 125` LODO): Confidence-normalized Comprehensiveness drops from `0.6551` `[0.629, 0.681]` ID to `0.5166` `[0.479, 0.554]` LODO (`p_orig: 0.7152 → 0.6413`), while remaining well above random baselines.
   - **Exploratory caveat:** Comparing linear weights on `LogReg` against token occlusion on `SVD+MLP` confounds architecture with explainer, uses a single seed, and MLP occlusion magnitudes vary across NumPy/BLAS software environments; multi-seed cross-model attribution parity (SHAP / Integrated Gradients) is reserved for future work.

---

## Reproducibility Quick Start

1. Install pinned dependencies from [`05_Reproducible_Experiment/requirements.txt`](05_Reproducible_Experiment/requirements.txt):
   ```bash
   pip install -r 05_Reproducible_Experiment/requirements.txt
   ```
2. Open [`05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb`](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb) inside `05_Reproducible_Experiment/` (with `data/*.csv` present).
3. Run all cells to regenerate `Deliverable_5_results.json` and both figures end-to-end. *Reproducibility note: linear models (`LogReg`, `LinearSVM`) reproduce within ±0.001 across environments; `SVD+MLP` is sensitive to underlying NumPy/BLAS builds and stochastic initialization.*

---

## Core References

- DeYoung, J., Jain, S., Rajani, N. F., Lehman, E., Xiong, C., Socher, R., & Wallace, B. C. (2020). ERASER: A benchmark to evaluate rationalized NLP models. *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL 2020)*, 4443–4458. https://doi.org/10.18653/v1/2020.acl-main.408
- Jacovi, A., & Goldberg, Y. (2020). Towards faithfully interpretable NLP systems: How should we define and evaluate faithfulness? *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL 2020)*, 4198–4205. https://doi.org/10.18653/v1/2020.acl-main.386
- Turcan, E., & McKeown, K. (2019). Dreaddit: A Reddit dataset for stress analysis in social media. *Proceedings of the Tenth International Workshop on Health Text Mining and Information Analysis (LOUHI 2019)*, 97–107. https://doi.org/10.18653/v1/D19-6213
