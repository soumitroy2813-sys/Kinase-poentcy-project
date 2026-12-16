# Data

## Included

- `targets.csv`: the six kinases, with ChEMBL target IDs and the UniProt accessions used to download protein sequences.
- `approved_library.csv`: 3,417 approved-drug records retrieved from ChEMBL (max phase 4) for the EGFR screen: `Drug_ID`, `Name`, `Drug` (SMILES). The original file repeated the EGFR sequence on every row; that column was dropped here.

## Not included, and how to recreate it

The training table is not committed because the notebook rebuilds it and the version with full protein sequences is large. Running `notebooks/kinase_pipeline.ipynb` creates it from ChEMBL and UniProt:

1. Download IC50 activities (units nM, relation "=") for the six targets in `targets.csv` that have a SMILES and a value.
2. Convert to pIC50 = 9 - log10(IC50 in nM).
3. Take the median per target-compound pair.
4. Keep pIC50 from 3 to 12 (clean run: 33,847 rows before, 33,772 after).
5. Split with `GroupShuffleSplit` (seed 42): by drug for the cold-drug split, by Murcko scaffold for the scaffold split.

The ChEMBL release and retrieval date were not recorded for the analysed table. Rerunning the download later may give slightly different rows, so state the date if you regenerate it.

## Optional slim training table

To share the cleaned data, run this in Colab after the notebook. It drops the repeated sequences (the six sequences are recoverable from `targets.csv` via UniProt):

```python
import pandas as pd
df = pd.read_csv(f"{BASE}/dti_chembl_clean.csv")
df[["TargetID", "DrugID", "Drug", "Y"]].to_csv("dti_chembl_clean_slim.csv", index=False)
```

Place the output here as `data/dti_chembl_clean_slim.csv` (a few MB). ChEMBL data are licensed CC BY-SA 3.0; keep attribution and the same licence for derived data files.
