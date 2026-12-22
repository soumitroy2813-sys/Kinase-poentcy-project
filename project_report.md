# Predicting Kinase Inhibitor Potency with Machine Learning and an EGFR Docking Assessment

**Soumit Roy**
Registration No. 25PG00101
MSc Bioinformatics and Biotechnology, Chanakya University
Supervisor: [Pradeep B Keshavanarayana]
24th December 2026

## Abstract

Predicting how strongly a compound inhibits a kinase can help prioritise candidates before laboratory testing. This project built drug-target models for six cancer-relevant kinases from 33,772 cleaned ChEMBL IC50 records converted to pIC50. Five algorithms (Ridge, Random Forest, XGBoost, an MLP and a sequence-based CNN) were compared on held-out drugs. The MLP achieved the lowest error (test MSE 0.483, Pearson 0.847). Three classical models were also tested on a scaffold split, where errors were higher. A docking assessment against EGFR did not recover the crystal pose at the top rank, so its results are treated as exploratory.

## 1. Introduction and objectives

Protein kinases are established drug targets in oncology, and computational models that estimate compound potency can reduce the number of compounds that need experimental testing. Models are often reported with random train and test splits, which can overstate performance when near-identical molecules appear on both sides. This project therefore emphasises evaluation on drugs and scaffolds the models have not seen.

The objectives were to:

- compare five modelling approaches of increasing complexity on one dataset;
- evaluate generalisation to unseen drugs and, for three models, unseen scaffolds;
- examine which input features drive predictions;
- screen approved drugs for EGFR and examine selected compounds by docking.

The study is a comparative computational analysis. It does not make claims about clinical efficacy, and no predictions were tested experimentally.

## 2. Data

Activity data were taken from ChEMBL for six kinases: EGFR (CHEMBL203), VEGFR2 (CHEMBL279), ABL1 (CHEMBL1862), SRC (CHEMBL267), CDK2 (CHEMBL301) and BRAF (CHEMBL5145). Only IC50 measurements in nM with the exact relation "=" were kept. Protein sequences were obtained from UniProt (P00533, P35968, P00519, P12931, P24941 and P15056, respectively).

IC50 values were converted with pIC50 = 9 - log10(IC50 in nM), so higher values mean higher potency. Repeat measurements for the same target-compound pair were collapsed to their median, so each row is one unique pair. The table contained 33,847 rows. Values below 3 (74 rows) or above 12 (1 row) were removed, leaving 33,772 rows. The input table was loaded from an earlier cached download, so the ChEMBL release and retrieval date were not recorded.

## 3. Methods

![Workflow of the project](../figures/diagrams/workflow.png)

### 3.1 Input representations

Ridge, Random Forest, XGBoost and the MLP received 2,448 features per pair: a 2,048-bit Morgan fingerprint of the drug (radius 2) and 400 dipeptide frequencies of the protein sequence. The CNN received encoded SMILES strings (up to 120 characters) and encoded protein sequences (up to 1,000 residues) and learned its own representations. Because both the algorithm and the input differ for the CNN, its comparison with the other models is not a controlled test of architecture alone.

![Inputs to each model](../figures/diagrams/feature_flow.png)

### 3.2 Models and training

All settings were fixed in advance and no hyperparameter search was run. Neural networks used a validation set for early stopping and restored the best validation weights. The random seed was 42 throughout.

| Component | Setting |
| --- | --- |
| Ridge | alpha 10 |
| Random Forest | 200 trees, max depth 20, max features sqrt |
| XGBoost | 400 trees, depth 7, learning rate 0.05, subsample 0.8, column sample 0.5 |
| MLP | 2,448 > 1,024 > 256 > 1, batch norm, ReLU, dropout 0.3, AdamW (lr 0.001, weight decay 0.0001), batch 256, up to 100 epochs, patience 10, learning-rate halving after 3 stagnant epochs; stopped at epoch 51 |
| CNN | Embedding 64; drug branch kernels 4, 6, 8 and protein branch kernels 4, 8, 12 (32, 64, 96 filters, max-pool); head 192 > 512 > 256 > 1; dropout 0.3; AdamW (lr 0.001, weight decay 0.0001), batch 128, up to 60 epochs, patience 8; stopped at epoch 38 |
| Docking | AutoDock Vina 1.2.5; 22 A cubic box centred on the co-crystal ligand (22.014, 0.253, 52.794); exhaustiveness 32; 9 modes; seed 42 |

### 3.3 Evaluation design

In the cold-drug split, whole drugs (grouped by SMILES) were held out: 23,652 rows for training, 3,400 for validation and 6,720 for testing. The notebook asserts that no drug appears in more than one set. In the scaffold split, Murcko scaffold groups were held out (27,188 training and 6,584 test rows), with an assertion that no scaffold is shared. Scaffold splitting reduces overlap but cannot guarantee low similarity between partitions, because compounds with different scaffolds can still be structurally close.

Four metrics were reported on the test set: mean squared error (MSE) in pIC50 units squared; Pearson and Spearman correlation; and the concordance index (CI), the fraction of correctly ordered pairs among pairs with different true values. CI was estimated from 20,000 random pairs and not from all pairs.

### 3.4 Interpretation

For the cold-drug XGBoost model, SHAP contributions were computed on 2,000 random test rows. Mean absolute contribution was calculated for each feature and summed within the drug-fingerprint and protein-dipeptide groups.

### 3.5 Screening and docking

An ensemble of XGBoost and Random Forest, trained on all cleaned data, predicted EGFR pIC50 for approved drugs (ChEMBL max phase 4). Each compound was flagged `In_training` if its ChEMBL identifier appears among the EGFR training rows, and `Known_EGFR` if its parent compound (largest fragment) matches an EGFR training parent. The maximum Tanimoto similarity to EGFR training compounds was also recorded.

Six compounds were docked into EGFR (PDB 1M17, chain A) with AutoDock Vina 1.2.5: four candidates (ponatinib, pazopanib, regorafenib, axitinib), erlotinib as a positive control and hydralazine as a negative control. Python prepared the receptor (protonation at pH 7.4) and ligands and parsed the output; Vina performed the docking. Two further quantities were computed for the best-scoring pose: the centroid distance to the crystal ligand, and the shortest distance from any ligand nitrogen or oxygen atom to the backbone nitrogen of Met769, the hinge residue in 1M17 numbering. Redocking of the co-crystal inhibitor erlotinib was assessed by a heavy-atom RMSD against the crystal pose, matching atoms of the same element without realignment.

## 4. Results

### 4.1 Cold-drug performance

| Model | MSE | Pearson | Spearman | CI | Time_s |
| --- | --- | --- | --- | --- | --- |
| Ridge | 0.825 | 0.718 | 0.716 | 0.768 | 3 |
| RandomForest | 0.619 | 0.815 | 0.82 | 0.819 | 32 |
| XGBoost | 0.598 | 0.812 | 0.815 | 0.815 | 42 |
| MLP | 0.483 | 0.847 | 0.847 | 0.835 | 23 |
| CNN | 0.659 | 0.786 | 0.787 | 0.801 | 255 |

Time_s is wall-clock training and prediction time. The MLP was best on every metric: its MSE is 41% lower than Ridge (0.483 against 0.825) and 19% lower than XGBoost (0.598). XGBoost and Random Forest were close to each other (0.598 and 0.619), and the CNN (0.659) and Ridge (0.825) were weakest. A clean rerun matched an earlier reference run exactly at the reported precision for Ridge, Random Forest, XGBoost and the MLP. The CNN moved from an MSE of 0.673 to 0.659, which shows that its result varies between GPU runs. That change is much smaller than the MLP-XGBoost gap, but only two runs exist, and no confidence intervals or significance tests were computed.

![Test error by model and split](../figures/clean_run/mse_by_split.png)

![Predicted versus actual pIC50 on the cold-drug test set (reference run; the CNN panel differs slightly from the clean run)](../figures/reference/pred_vs_actual_all.jpg)

![MLP learning curve (reference run)](../figures/reference/mlp_learning_curve.jpg)

### 4.2 Scaffold performance

| Model | MSE | Pearson | Spearman | CI |
| --- | --- | --- | --- | --- |
| Ridge | 0.961 | 0.673 | 0.665 | 0.742 |
| RandomForest | 0.744 | 0.771 | 0.775 | 0.789 |
| XGBoost | 0.735 | 0.765 | 0.763 | 0.784 |

The scaffold results are identical in the clean and reference runs. MSE was higher than on the cold-drug split for each model: by 0.136 for Ridge, 0.125 for Random Forest and 0.137 for XGBoost. These comparisons are indicative only, because the two splits contain different compounds and test sizes (6,720 and 6,584 rows). XGBoost had the lowest scaffold MSE, while Random Forest had the highest correlations and concordance. The MLP and CNN were not evaluated on this split.

### 4.3 Feature contributions

Drug fingerprint bits accounted for 90.66% of the mean absolute SHAP contribution and protein dipeptide features for 9.34%. The highest-ranked features were fingerprint bits 378, 1152 and 1928, followed by bits 1452, 875 and 1816; the dipeptides AD and AG appear in the top 20. These values are magnitudes and do not show whether a feature raises or lowers predicted potency. With only six targets, a small protein share is expected and does not show that the protein is unimportant.

![Top 20 features by mean absolute SHAP contribution (XGBoost)](../figures/reference/feature_importance.jpg)

![Example substructures behind the top fingerprint bits](../figures/reference/top_bits_substructures.jpg)

### 4.4 Screening

The screening tables below come from the earlier reference run, and the clean-run screening tables are not yet available. The highest-ranked compounds overall were drugs already in the EGFR training data, such as afatinib and dacomitinib, which is expected. Among compounds not flagged as known EGFR actives, predicted pIC50 values were in a narrow band of 7.2 to 7.5, and maximum similarity to EGFR training compounds was below 0.35 for all of them.

| Compound | Predicted pIC50 | Max similarity to EGFR training compounds |
| --- | --- | --- |
| Asciminib hydrochloride | 7.47 | 0.29 |
| Axitinib | 7.46 | 0.28 |
| Encorafenib | 7.46 | 0.31 |
| Selumetinib sulfate | 7.27 | 0.3 |
| Hydroxychloroquine sulfate | 7.23 | 0.35 |
| Avatrombopag maleate | 7.21 | 0.26 |

Because these compounds are structurally distant from the training data, their predictions are extrapolations and should be treated as hypotheses. Several are not EGFR inhibitors by design, and unrelated drugs receive similar scores, so the ranking has limited discriminating power in this range.

### 4.5 Docking

| Drug | Role | Vina_kcal_mol | LigEff | Pred_pIC50 | Centroid_dist_to_crystal_A | Hinge_dist_A |
| --- | --- | --- | --- | --- | --- | --- |
| PONATINIB | candidate | -10.267 | 0.263 | 7.09 | 3.48 | 5.45 |
| PAZOPANIB | candidate | -9.186 | 0.296 | 7.11 | 5.51 | 7.98 |
| REGORAFENIB | candidate | -9.11 | 0.276 | 6.93 | 5.35 | 3.91 |
| AXITINIB | candidate | -8.705 | 0.311 | 7.46 | 1.48 | 3.92 |
| ERLOTINIB | control | -7.662 | 0.264 | 7.49 | 2.99 | 4.22 |
| HYDRALAZINE | negative | -6.598 | 0.55 | 7.18 | 5.41 | 8.47 |

Ponatinib had the most negative Vina score (-10.267 kcal/mol). Erlotinib, the known EGFR inhibitor used as the positive control, scored less negatively than all four candidates, and its hinge distance was 4.22 A. Axitinib had the smallest centroid offset from the crystal ligand (1.48 A). Hydralazine, the negative control, had the highest ligand efficiency because it is small, and its predicted pIC50 (7.18) was close to those of the candidates. The ordering by machine-learning prediction therefore differs from the ordering by docking score.

Redocking of erlotinib did not return the crystal pose as the top-ranked pose:

| Setting | Pose | Vina_kcal_mol | RMSD_A |
| --- | --- | --- | --- |
| box 22 / exh 32 | 1 | -7.662 | 5.28 |
| box 22 / exh 32 | 6 | -7.398 | 1.16 |
| box 16 / exh 64 | 1 | -7.441 | 3.6 |
| box 16 / exh 64 | 6 | -7.144 | 1.33 |

With the main settings the top-ranked pose lay 5.28 A from the crystal pose, and a pose within 1.16 A ranked sixth. A smaller box with higher exhaustiveness gave 3.60 A for the top pose and 1.33 A for the sixth. The sixth pose scored only about 0.3 kcal/mol worse than the top one in both settings. Between the reference and clean runs the erlotinib score changed from -7.356 to -7.662 kcal/mol and its hinge distance from 3.00 to 4.22 A, whereas the other compounds changed by 0.1 kcal/mol or less in score; the outputs do not show the reason.

![Redocking RMSD by pose rank](../figures/clean_run/redocking_rmsd_by_rank.png)

## 5. Discussion

The MLP's lead over the tree models suggests that a regularised neural network can exploit interactions between fingerprint bits that the trees capture less efficiently on this dataset. This explanation was not tested, for instance by tuning the trees, and the difference could also reflect the chosen settings. The weaker CNN result is consistent with the small number of training pairs for learning representations from scratch, but representation, architecture and optimisation could also contribute, so no single cause is claimed.

The 90.7% drug share of feature contributions indicates that predictions are driven mostly by compound features. Since only six kinases are included, the models may mainly learn which compounds tend to be potent, with limited ability to separate kinases. An ablation, such as shuffling the protein features, would be needed to test this.

The docking assessment shows the limits of a quick protocol. Failing to rank the crystal pose first means that the Vina scores should not be used to rank candidates with confidence, and the agreement between docking and the machine-learning ranking is weak. Docking here is useful mainly to inspect plausible binding modes.

## 6. Limitations

- Only six kinases are included, and no predictions were validated experimentally.
- The MLP and CNN were not evaluated on the scaffold split, and neural models were run once or twice with no confidence intervals.
- No hyperparameter search was run, so model rankings depend on the chosen settings.
- Screening used an XGBoost and Random Forest ensemble trained on all cleaned data, so test rows were included in its training data.
- The docking protocol did not recover the crystal pose at the top rank.
- The ChEMBL release was not recorded. Clean-run per-target metrics, screening tables and figures were not available; figures marked reference come from an earlier run with the same data and settings.

## 7. Reproducibility

The clean notebook runs end to end in Google Colab on a Tesla T4 GPU, reads cached inputs, writes all outputs to a separate folder and finishes with a manifest of package versions, settings, counts and the Vina version. The run used Python 3.13.18, PyTorch 2.14.1, scikit-learn 1.6.1, XGBoost 3.4.1 and RDKit 2026.9.3. Seven automated consistency checks pass on the stored result tables. GPU training is not exactly repeatable, as the CNN difference shows. The repository holds the notebook, the original archived notebook, result tables, the run manifest and an evidence register stating how each claim was checked.

## 8. Conclusion and future work

An MLP on fingerprint and dipeptide features gave the lowest error on unseen drugs, and the result reproduced across runs. Errors on a scaffold split were higher for the three classical models tested. The EGFR docking assessment did not reproduce the crystal pose at the top rank, so conclusions about individual candidates should be treated as hypotheses.

Future work includes repeating the neural models over several seeds, running the MLP and CNN on the scaffold split, adding a systematic hyperparameter search, extending the target set beyond six kinases, testing pretrained molecular and protein representations, and improving the docking protocol before relying on pose rankings.

## References

1. ChEMBL interface documentation, assay and activity questions: https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/chembl-data-questions
2. RDKit documentation, Getting Started in Python: https://www.rdkit.org/docs/GettingStartedInPython.html
3. RCSB Protein Data Bank entry 1M17, EGFR tyrosine kinase domain with erlotinib: https://www.rcsb.org/structure/1M17
4. AutoDock Vina documentation, basic docking: https://autodock-vina.readthedocs.io/en/latest/docking_basic.html
5. AutoDock Vina documentation, Python scripting: https://autodock-vina.readthedocs.io/en/latest/docking_python.html
6. UMAP-based clustering split for rigorous evaluation of AI models (discussion of scaffold-split limitations): https://pmc.ncbi.nlm.nih.gov/articles/PMC12153141/
