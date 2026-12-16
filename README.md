# Kinase-poentcy-project
# by SOUMIT ROY 
# Kinase Inhibitor Potency Prediction and EGFR Docking Assessment

Predicts pIC50 for drug-kinase pairs from drug structure and protein sequence, compares five models, and checks selected EGFR candidates by docking.

## Main result (clean run, 16 Dec 2026)

| Model | MSE | Pearson | Spearman | CI |
| --- | --- | --- | --- | --- |
| Ridge | 0.825 | 0.718 | 0.716 | 0.768 |
| RandomForest | 0.619 | 0.815 | 0.82 | 0.819 |
| XGBoost | 0.598 | 0.812 | 0.815 | 0.815 |
| MLP | 0.483 | 0.847 | 0.847 | 0.835 |
| CNN | 0.659 | 0.786 | 0.787 | 0.801 |

The MLP has the lowest cold-drug error. Ridge, Random Forest, XGBoost and MLP reproduce the earlier reference run exactly at the reported precision; the CNN differs slightly (MSE 0.659 here, 0.673 in the reference run). Scaffold results (Ridge, Random Forest, XGBoost only) are identical to the reference run. See `results/comparison/run_comparison.md`.

## Data

- ChEMBL IC50 (nM, relation "="), six kinases: EGFR, VEGFR2, ABL1, SRC, CDK2, BRAF.
- pIC50 = 9 - log10(IC50 nM); one row per target-compound pair (median of repeats).
- 33,847 rows before cleaning; 74 below pIC50 3 and 1 above 12 removed; 33,772 kept.
- Cold-drug split: 23,652 train / 3,400 validation / 6,720 test. Scaffold split: 27,188 train / 6,584 test.
- ChEMBL release and retrieval date were not recorded (the cached file was reused). See `docs/DATA_AND_LICENSES.md`.

## Method

- Features: 2,048-bit Morgan fingerprint (radius 2) plus 400 dipeptide frequencies for Ridge, Random Forest, XGBoost and MLP; raw SMILES and protein sequence for the CNN.
- Fixed settings, seed 42, no hyperparameter search. All settings are in `results/clean_run/manifest/run_manifest.json`.
- Evaluation: cold-drug split (no shared drugs) and Murcko-scaffold split (no shared scaffolds); both checked by assertions in the notebook.
- Interpretation: XGBoost SHAP contributions. Drug fingerprint bits account for 90.7% and protein dipeptides for 9.3% of mean absolute contribution.

## Docking (AutoDock Vina 1.2.5, EGFR 1M17, box 22 A, exhaustiveness 32, 9 modes)

| Drug | Role | Vina_kcal_mol | Pred_pIC50 | Centroid_dist_to_crystal_A | Hinge_dist_A |
| --- | --- | --- | --- | --- | --- |
| PONATINIB | candidate | -10.267 | 7.09 | 3.48 | 5.45 |
| PAZOPANIB | candidate | -9.186 | 7.11 | 5.51 | 7.98 |
| REGORAFENIB | candidate | -9.11 | 6.93 | 5.35 | 3.91 |
| AXITINIB | candidate | -8.705 | 7.46 | 1.48 | 3.92 |
| ERLOTINIB | control | -7.662 | 7.49 | 2.99 | 4.22 |
| HYDRALAZINE | negative | -6.598 | 7.18 | 5.41 | 8.47 |

- Redocking of the co-crystal inhibitor erlotinib did not return the crystal pose as the top-ranked pose: RMSD 5.28 A (box 22 A) and 3.60 A (box 16 A, exhaustiveness 64). Pose 6 is within 1.16 A and 1.33 A respectively.
- Docking is an exploratory structural check. Scores do not establish potency, and the negative control hydralazine receives a predicted pIC50 of 7.18, similar to the candidates.
- `Centroid_dist_to_crystal_A` is a centroid distance, not an RMSD. `Hinge_dist_A` is the shortest ligand N/O distance to the Met769 backbone N, not a confirmed hydrogen bond.

## Reproduce

1. Open `notebooks/kinase_pipeline.ipynb` in Colab with a T4 GPU and run all cells.
2. Outputs are written to `AI_ML_Final/clean_run/` on Drive. Package versions are in the run manifest.
3. GPU training is not exactly repeatable; the CNN changed slightly between runs.

## Repository map

```text
notebooks/            clean notebook (+ archive/ original)
scripts/              audit_results.py, compare_runs.py, make_results_figure.py, capture_environment.py
tests/                consistency tests for reference and clean-run tables
results/reference/    earlier uploaded snapshot (read-only)
results/clean_run/    metrics, interpretation, docking, manifest from the clean run
results/comparison/    audit and run-comparison output
figures/reference/    figures from the reference run
reports/              project_report (md, pdf), source_manifest.csv
docs/                 reproducibility, evidence register, upload guide, data and licences
```

## Limitations

- Six kinases only; no experimental validation.
- MLP and CNN were not evaluated on the scaffold split.
- One training run per neural model in each snapshot; no confidence intervals or significance tests.
- Screening used an XGBoost + Random Forest ensemble trained on all cleaned data; the clean-run screening tables are not yet in this repository.
- Figures in `figures/reference/` come from the reference run (the CNN panel differs slightly from the clean run).

## Data, licences and use

ChEMBL and PDB 1M17 terms apply to derived files; see `docs/DATA_AND_LICENSES.md`. No code licence is assigned yet. Academic research use only; not a clinical tool.
