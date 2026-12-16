"""Compare the clean run with the reference snapshot (aggregate tables only)."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REF, NEW = ROOT / 'results/reference', ROOT / 'results/clean_run'

def diff(ref, new, key, cols):
    m = ref.merge(new, on=key, suffixes=('_ref', '_clean'))
    for c in cols:
        m[c + '_delta'] = (m[c + '_clean'] - m[c + '_ref']).round(4)
    return m[[key] + [x for c in cols for x in (c + '_ref', c + '_clean', c + '_delta')]]

cold = diff(pd.read_csv(REF / 'cold/final_comparison_cold.csv'), pd.read_csv(NEW / 'metrics/final_comparison_cold.csv'), 'Model', ['MSE', 'Pearson', 'Spearman', 'CI'])
scaf = diff(pd.read_csv(REF / 'scaffold/results_scaffold_split.csv'), pd.read_csv(NEW / 'metrics/results_scaffold_split.csv'), 'Model', ['MSE', 'Pearson', 'Spearman', 'CI'])
dock = diff(pd.read_csv(REF / 'docking/docking_results_EGFR_v2.csv').rename(columns={'Dist_to_crystal_A': 'Centroid_dist_to_crystal_A'}),
            pd.read_csv(NEW / 'docking/docking_results_EGFR.csv'), 'Drug', ['Vina_kcal_mol', 'Centroid_dist_to_crystal_A', 'Hinge_dist_A'])
out = ROOT / 'results/comparison'; out.mkdir(parents=True, exist_ok=True)
with open(out / 'run_comparison.md', 'w') as f:
    for title, t in [('Cold-drug', cold), ('Scaffold', scaf), ('Docking', dock)]:
        f.write(f'## {title}\n\n{t.to_string(index=False)}\n\n')
print(open(out / 'run_comparison.md').read())
