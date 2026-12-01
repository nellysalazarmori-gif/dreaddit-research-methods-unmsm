# Research Methods & Scientific Integrity in AI — Doctoral Project Deliverables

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
To guarantee **100% open reproducibility, methodological rigor, and full empirical verifiability** without relying on private or synthetic datasets, this project transitioned to an empirical audit on the peer-reviewed public benchmark **Dreaddit** (Turcan & McKeown, 2019), comprising **3,553 real Reddit text segments** across five distinct stress domains (*Abuse*, *Anxiety*, *Financial*, *PTSD*, and *Social*; 52.3% stress-positive). All deliverables below have been rebuilt from scratch around this dataset, with verified DOIs, live PRISMA 2020 screening logs, and fully executable multi-seed experiments.

---

## Deliverables Roadmap & Status

| # | Deliverable | Status | Primary Documents & Artifacts |
|---|---|---|---|
| **01** | **Research Topic, Question & Paradigm** | Completed | [PDF](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.pdf) · [DOCX](01_Topic_RQ_Paradigm/Deliverable_1_Dreaddit_Nelly_Salazar.docx) |
| **02** | **Method-Fit Matrix** | Completed | [PDF](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.pdf) · [DOCX](02_Method_Fit_Matrix/Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.docx) |
| **03** | **Research Protocol & Experimental Design** | Completed | [PDF](03_Research_Protocol/Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.pdf) · [DOCX](03_Research_Protocol/Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.docx) |
| **04** | **PRISMA 2020 Mini-Review & Gap Analysis** | Completed | [PDF](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.pdf) · [DOCX](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.docx) · [PRISMA Diagram](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_2020_Diagram_Dreaddit.png) · [Screening Log (XLSX)](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.xlsx) · [CSV](04_PRISMA_Review_and_Gap_Analysis/Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.csv) |
| **05** | **Reproducible Experiment (In-Domain vs. LODO + XAI Faithfulness)** | Completed | [PDF](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.pdf) · [DOCX](05_Reproducible_Experiment/Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.docx) · [Jupyter Notebook](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb) · [Fig 1](05_Reproducible_Experiment/Deliverable_5_Fig1_InDomain_vs_LODO.png) · [Fig 2](05_Reproducible_Experiment/Deliverable_5_Fig2_XAI_Faithfulness.png) |
| **06** | **Reproducibility Audit Report (Turcan & McKeown, 2019)** | In Progress | *Scheduled next* |
| **07** | **Model Card, Datasheet & Integrity Scorecard** | In Progress | *Scheduled next* |

---

## Key Empirical Highlights (Deliverables 4 & 5)

1. **PRISMA 2020 Evidence Synthesis (Deliverable 4):** Systematic literature screening across **21 tightly scoped, 100% Crossref-verified peer-reviewed studies** (after excluding 4 off-scope records at full-text eligibility) confirmed a clear methodological gap: `0/21` jointly pair Leave-One-Domain-Out (LODO) stress tests with quantitative XAI faithfulness metrics.
2. **Asymmetric Cross-Domain Drop (Deliverable 5 — Leak-Free `GroupShuffleSplit` by `post_id`):** Across 5 random seeds (`42, 7, 123, 256, 999`) on `3,553` Dreaddit segments from `2,929` unique posts:
   - `TF-IDF + Logistic Regression`: In-Domain Macro-F1 = **0.7449 ± 0.0226** (95% CI `[0.717, 0.773]`) vs. LODO = **0.7323 ± 0.0316** (`-1.26 pp`; mean drop not statistically distinguishable from zero).
   - `TF-IDF + Linear SVM`: In-Domain Macro-F1 = **0.7389 ± 0.0147** (95% CI `[0.721, 0.757]`) vs. LODO = **0.7297 ± 0.0290** (`-0.92 pp`).
   - `TF-IDF + SVD + MLP`: In-Domain Macro-F1 = **0.7375 ± 0.0150** (95% CI `[0.719, 0.756]`) vs. LODO = **0.7111 ± 0.0284** (`-2.64 pp`).
   - Per-domain comparison against each domain's own in-domain baseline reveals a consistent asymmetric drop in **Social** across all three model families (`LogReg`: `-4.13 pp`, `SVM`: `-2.26 pp`, `SVD+MLP`: **`-5.55 pp`** to `0.6644`).
3. **Ablation Study:** Stronger L2 regularization (`C=0.25`) produced the largest drop in LODO **Macro-F1** (`0.7323 → 0.7101`, `-2.21 pp`), whereas removing English stopwords caused the largest drop in LODO **AUROC** (`0.8286 → 0.8055`, `-2.31 pp`) and the second-largest drop in Macro-F1 (`-1.71 pp`).
4. **XAI Faithfulness (ERASER Perturbation at 20% — Linear vs. Non-Linear MLP, Controlled for Initial Confidence):**
   - `LogReg` (linear weights): Comprehensiveness stays flat (`+0.2707` ID → `+0.2739` LODO; confidence-normalized `Comp / p_orig`: `0.4100 → 0.4200`, `p_orig: 0.6602 → 0.6520`).
   - `SVD + MLP` (leave-one-token-out occlusion): Raw Comprehensiveness drops `-25.8%` (`+0.4557` ID → `+0.3379` LODO); even after controlling for lower out-of-domain initial confidence (`p_orig: 0.7152 → 0.6413`), confidence-normalized Comprehensiveness still drops **`-17.3%`** (`0.6372 → 0.5269`), while remaining well above random baselines (`+0.0259`).

---

## Folder Structure

```text
deliverable/
├── README.md
├── 01_Topic_RQ_Paradigm/
│   ├── Deliverable_1_Dreaddit_Nelly_Salazar.docx
│   └── Deliverable_1_Dreaddit_Nelly_Salazar.pdf
├── 02_Method_Fit_Matrix/
│   ├── Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.docx
│   └── Deliverable_2_Method_Fit_Matrix_Dreaddit_Nelly_Salazar.pdf
├── 03_Research_Protocol/
│   ├── Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.docx
│   └── Deliverable_3_Research_Protocol_Dreaddit_Nelly_Salazar.pdf
├── 04_PRISMA_Review_and_Gap_Analysis/
│   ├── Deliverable_4_PRISMA_2020_Diagram_Dreaddit.png
│   ├── Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.docx
│   ├── Deliverable_4_PRISMA_Review_and_Gap_Analysis_Dreaddit_Nelly_Salazar.pdf
│   ├── Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.csv
│   └── Deliverable_4_PRISMA_Screening_Log_Dreaddit_Nelly_Salazar.xlsx
└── 05_Reproducible_Experiment/
    ├── Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb
    ├── Deliverable_5_Fig1_InDomain_vs_LODO.png
    ├── Deliverable_5_Fig2_XAI_Faithfulness.png
    ├── Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.docx
    ├── Deliverable_5_Reproducible_Experiment_Dreaddit_Nelly_Salazar.pdf
    └── data/
        ├── train_data.csv
        ├── validation_data.csv
        └── test-data.csv
```

---

## Reproducibility Quick Start

To re-run the Deliverable 5 experiment locally or in Google Colab:
1. Open [`05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb`](05_Reproducible_Experiment/Deliverable_5_Dreaddit_Experiment_Nelly_Salazar.ipynb).
2. Ensure the three CSV files in `05_Reproducible_Experiment/data/` are available in the notebook's `data/` directory.
3. Run all cells (Python 3.10+, `scikit-learn`, `pandas`, `numpy`, `matplotlib`). Fixed seeds (`42, 7, 123, 256, 999`) reproduce the exact tables and figures reported in the PDF/DOCX.

---

## Core References

- DeYoung, J., Jain, S., Rajani, N. F., Lehman, E., Xiong, C., Socher, R., & Wallace, B. C. (2020). ERASER: A benchmark to evaluate rationalized NLP models. *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL 2020)*, 4443–4458. https://doi.org/10.18653/v1/2020.acl-main.408
- Turcan, E., & McKeown, K. (2019). Dreaddit: A Reddit dataset for stress analysis in social media. *Proceedings of the Tenth International Workshop on Health Text Mining and Information Analysis (LOUHI 2019)*, 97–107. https://doi.org/10.18653/v1/D19-6213
