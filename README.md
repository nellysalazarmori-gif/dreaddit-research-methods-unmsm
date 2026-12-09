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

> **Data Licensing & Ethics Note:** Dreaddit is distributed by its authors at <https://www.cs.columbia.edu/~eturcan/data/dreaddit.zip> (Turcan & McKeown, 2019). The authors state no licence for the data, and the texts are posts written by Reddit users, so **the raw posts are not redistributed in this repository**. [`05_Reproducible_Experiment/get_data.py`](05_Reproducible_Experiment/get_data.py) downloads the official release and rebuilds the three CSVs used by the notebook in the same row order (`data/dreaddit_split_ids.csv` lists segment ids only); `train_data.csv` and `validation_data.csv` are a split of the official training file, and `test-data.csv` is the official test file. The data are used only for non-commercial academic research, and no verbatim user post appears in any report or slide deck.

---

## Deliverables Roadmap & Status

| # | Deliverable | Status | Primary Documents & Artifacts |
|---|---|---|---|
| **01** | **Research Topic, Question & Paradigm** | Completed (rev. Dec 8) | [PDF](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.pdf) · [DOCX](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.docx) |
| **02** | **Method-Fit Matrix** | Completed (update note Dec 9) | [PDF](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.pdf) · [DOCX](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.docx) |
| **03** | **Research Protocol v1.0 & v2.0 (Post-Review Living Update)** | Completed (v2.0) | [v2.0 PDF](03_Research_Protocol/Deliverable_3_Research_Protocol_v2.0_Dreaddit_Nelly_Salazar.pdf) · [v2.0 DOCX](03_Research_Protocol/Deliverable_3_Research_Protocol_v2.0_Dreaddit_Nelly_Salazar.docx) · [v1.0 PDF](03_Research_Protocol/Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.pdf) |
| **04** | **PRISMA 2020 Mini-Review & Gap Analysis** | Completed (Scopus + Semantic Scholar update and uniform re-screening, Dec 9) | [PDF](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.pdf) · [DOCX](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.docx) · [PRISMA Diagram](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_2020_Diagram_Dreaddit.png) · [Screening Log (XLSX)](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.xlsx) · [CSV](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.csv) · [Evidence Matrix (CSV)](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_Evidence_Matrix_Dreaddit_Nelly_Salazar.csv) |
| **05** | **Reproducible Experiment (GroupSplit vs. LODO + Exploratory XAI)** | Completed | [PDF](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.pdf) · [DOCX](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.docx) · [Jupyter Notebook](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb) · [requirements.txt](05_Reproducible_Experiment/requirements.txt) · [Results JSON](05_Reproducible_Experiment/Deliverable_5_results.json) · [Fig 1](05_Reproducible_Experiment/Deliverable_5_Fig1_InDomain_vs_LODO.png) · [Fig 2](05_Reproducible_Experiment/Deliverable_5_Fig2_XAI_Faithfulness.png) |
| **06** | **Reproducibility Audit & Reviewer's Chair Self-Audit** | Completed | [PDF](06_Reproducibility_Audit/Deliverable_6_Reproducibility_Audit_Dreaddit_Nelly_Salazar.pdf) · [DOCX](06_Reproducibility_Audit/Deliverable_6_Reproducibility_Audit_Dreaddit_Nelly_Salazar.docx) |
| **07** | **Model Card, Datasheet, Bias Audit & Integrity Scorecard** | Completed | [PDF](07_Model_Card_Datasheet_Integrity/Deliverable_7_Model_Card_Datasheet_Integrity_Dreaddit_Nelly_Salazar.pdf) · [DOCX](07_Model_Card_Datasheet_Integrity/Deliverable_7_Model_Card_Datasheet_Integrity_Dreaddit_Nelly_Salazar.docx) |
| **08** | **Final Presentation (2-Line Snapshot + 200-Word Abstract + Backup)** | Completed | [Presentation PDF](08_Final_Presentation_Dec13/Presentacion_Final_Research_Methods_Nelly_Salazar.pdf) · [HTML](08_Final_Presentation_Dec13/Presentacion_Final_Research_Methods_Nelly_Salazar.html) · 5-slide deck; separate backup slide A1, same test segments: [PDF](08_Final_Presentation_Dec13/Backup_Slide_A1_Same_Segments_Nelly_Salazar.pdf) · [HTML](08_Final_Presentation_Dec13/Backup_Slide_A1_Same_Segments_Nelly_Salazar.html) |
| **09** | **Class Labs Portfolio (Sessions 11–14: DMP, Bias Audit, Ethics, Calibration)** | Completed | [S11 DMP](09_Class_Labs_Sessions_11_to_14/Session11_DMP_Dreaddit_Nelly_Salazar.pdf) · [S12 Bias Audit](09_Class_Labs_Sessions_11_to_14/Session12_Bias_Audit_Report_Adult_Nelly_Salazar.pdf) · [S13 Publication Ethics](09_Class_Labs_Sessions_11_to_14/Session13_Publication_Ethics_Nelly_Salazar.pdf) · [S14 Calibration](09_Class_Labs_Sessions_11_to_14/Session14_Calibration_Review_Nelly_Salazar.pdf) |

---

## Key Empirical Highlights (Deliverables 4 & 5, v4.3 — December 9, 2026)

1. **PRISMA 2020-Guided Mini-Review (Deliverable 4):** Crossref + Europe PMC (November 29, 2026) and a search update in Scopus and Semantic Scholar with the same strings (December 9, 2026): 635 records identified, 568 screened, **48 studies included** after a uniform re-screening with one operational rule per pillar (all with DOI; single reviewer, without dual-coder kappa; every decision, reason and change in the screening log). An evidence-extraction matrix codes each included study for stress/mental-health text, cross-domain evaluation, XAI and quantitative faithfulness. The closest studies cover parts of the problem (cross-source generalization with qualitative SHAP; faithfulness on independently trained models; faithfulness across separately fine-tuned models for distinct tasks); **none of the 48 included studies** jointly evaluates predictive robustness and perturbation-based faithfulness when the same stress classifier is transferred to a held-out thematic domain. Limitations (update records coded from title/abstract, single-reviewer re-screening, ambiguous uses of *faithfulness*) are disclosed in Deliverable 4, Section 5.
2. **Cross-Domain Transfer (Deliverable 5 — post-level leakage-controlled `GroupShuffleSplit` by `post_id`, training-only preprocessing):** Pooling the three CSVs (official release) for internal `GroupShuffleSplit`/LODO comparison (`3,553` segments, `2,929` unique posts; the dataset audit notes `21` duplicate texts, 15 of them across different posts, and `35.4%` of segments with annotator confidence `< 0.8`, retained in the main analysis). Linear models use 5 seeds; `SVD+MLP` uses 20. Paired t-test across domains (`df = 4`; exploratory, because the five LODO training sets overlap and the domains are not independent observations):
   - `TF-IDF + Logistic Regression`: Domain-Mean ID = **0.7320** (Pooled `0.7440`) → LODO = **0.7317 ± 0.0319** (**Paired Δ = `-0.03 pp`, `t = -0.028, p = 0.979`**); 95% CI `[-3.1, +3.0] pp`.
   - `TF-IDF + Linear SVM`: Domain-Mean ID = **0.7270** (Pooled `0.7380`) → LODO = **0.7286 ± 0.0279** (**Paired Δ = `+0.16 pp`, `t = +0.176, p = 0.869`**).
   - `TF-IDF + SVD + MLP` (20 seeds): Domain-Mean ID = **0.7306** (Pooled `0.7412`) → LODO = **0.7148 ± 0.0171** (**Paired Δ = `-1.58 pp`, `t = -2.187, p = 0.094`**).
   - **Takeaway:** No statistically significant aggregate drop (power to detect 2 pp ≈ `0.29`–`0.55`, so non-significance does not imply equivalence). Under Deliverable 2's falsifiability criterion (drops `< 2 pp` in *all five* domains) the vulnerability hypothesis is **not refuted**: **Social** drops in all three models (`LogReg -3.79 pp`, `SVM -2.26 pp`, `MLP -2.07 pp`). For the deterministic linear models the drop is stable and persists on a deduplicated high-confidence subset (`LogReg -4.69 pp`); for the MLP its magnitude is seed-sensitive, and its largest drop is in **Financial** (`-4.15 pp`). PTSD improves under LODO for the linear models (`LogReg +2.85 pp`).
   - **Same test segments (v4.2):** scoring the in-domain and the LODO model on identical held-out segments, with nearly equal training sizes, Social still drops in every seed for the linear models (`LogReg -4.49 pp`, `SVM -4.20 pp`) and in 17 of 20 seeds for the MLP (`-2.41 pp`). Filtering separately, the Social drop survives removing duplicate texts (`LogReg -2.41 pp`) and grows when only low-confidence labels are removed (`-6.47 pp`). **v4.3:** on the same segments AUROC falls less than Macro-F1 (Social `-1.29` to `-1.79 pp`), the Social loss is mainly false alarms (LogReg false-positive rate `0.29 → 0.42`, recall `0.74 → 0.81`), and the MLP pattern holds with `max_iter = 300` (no convergence warnings; Social `-2.48 pp`, 17/20 seeds).
3. **Weak vs. tuned baselines:** Tuning C with `GroupKFold` inside the training data (same budget for both linear models) changes Macro-F1 by ≤ `0.84 pp`; conclusions do not depend on tuning. On the official Turcan & McKeown split, our lexical LogReg baseline reaches Macro-F1 `0.7138`.
4. **Ablation Study (`TF-IDF + LogReg`, LODO, single configuration):** Stronger L2 regularization (`C=0.25`) produced the largest drop in LODO **Macro-F1** (`0.7317 → 0.7082`, `-2.34 pp`), whereas removing English stopwords caused the largest drop in LODO **AUROC** (`0.8286 → 0.8055`, `-2.31 pp`) and the second-largest drop in Macro-F1 (`-1.86 pp`).
5. **Exploratory XAI Faithfulness Audit (ERASER at `k = 20%`, seed `42`):**
   - `LogReg` (unigram coefficient-based attribution): confidence-normalized Comprehensiveness stays flat (`0.4175` `[0.409, 0.426]` ID → `0.4257` `[0.422, 0.429]` LODO) and Sufficiency stays far below random (`-0.239 → -0.243` vs. `+0.082`).
   - `SVD + MLP` (leave-one-token-out occlusion, `n = 120` ID / `n = 125` LODO): normalized Comprehensiveness `0.6839` `[0.655, 0.713]` ID → `0.4171` `[0.378, 0.456]` LODO, above random baselines.
   - **v4.2 checks:** both explainers beat a 20-permutation random baseline in-domain *and* under LODO on every text; explaining LogReg with the same token occlusion as the MLP gives `0.444 → 0.453` (on the MLP's own texts the change is `+0.023` for LogReg vs. `-0.267` for the MLP). **v4.3:** on identical texts explained by the in-domain and the LODO model, the change is `+0.004` (LogReg) vs. `-0.278` (MLP). Two clean runs gave byte-identical JSON (SHA-256 in Deliverable 6).
   - **Exploratory caveat:** the audit suggests that LogReg attribution faithfulness remains stable under the evaluated domain shifts; it uses a single seed and five domains, and the architecture comparison is still confounded with the representation (TF-IDF vs. SVD). A multi-seed SHAP / Integrated Gradients audit is reserved for the thesis phase.

---

## Reproducibility Quick Start

1. Install pinned dependencies from [`05_Reproducible_Experiment/requirements.txt`](05_Reproducible_Experiment/requirements.txt):
   ```bash
   pip install -r 05_Reproducible_Experiment/requirements.txt
   ```
2. Open [`05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb`](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb) inside `05_Reproducible_Experiment/`. If `data/*.csv` are missing, the loading cell runs `get_data.py` automatically (or run `python get_data.py` first).
3. Run all cells to regenerate `Deliverable_5_results.json` and both figures end-to-end. *Reproducibility note: the linear models are deterministic and reproduce exactly with the pinned environment (two clean runs produced byte-identical JSON); `SVD+MLP` varies with the random seed, so it is averaged over 20 seeds and its SD is reported.*

## AI-Use Disclosure

AI tools were used under the Session 13 AI-use policy; every use, what was kept and how it was verified is recorded in [`prompt_log.md`](prompt_log.md). A dated addendum (9 December 2026) in the Session 13 document reconciles the signed declaration with this log.

---

## Core References

- DeYoung, J., Jain, S., Rajani, N. F., Lehman, E., Xiong, C., Socher, R., & Wallace, B. C. (2020). ERASER: A benchmark to evaluate rationalized NLP models. *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL 2020)*, 4443–4458. https://doi.org/10.18653/v1/2020.acl-main.408
- Jacovi, A., & Goldberg, Y. (2020). Towards faithfully interpretable NLP systems: How should we define and evaluate faithfulness? *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL 2020)*, 4198–4205. https://doi.org/10.18653/v1/2020.acl-main.386
- Turcan, E., & McKeown, K. (2019). Dreaddit: A Reddit dataset for stress analysis in social media. *Proceedings of the Tenth International Workshop on Health Text Mining and Information Analysis (LOUHI 2019)*, 97–107. https://doi.org/10.18653/v1/D19-6213
