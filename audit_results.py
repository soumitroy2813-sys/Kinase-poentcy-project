"""Audit supplied aggregate tables; does not validate training or recompute predictions."""
from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd

METRICS = ['MSE', 'Pearson', 'Spearman', 'CI']

def validate(df):
    required = {'Model', *METRICS}
    if not required.issubset(df.columns):
        raise ValueError(f'Missing columns: {required - set(df.columns)}')
    if df['Model'].duplicated().any():
        raise ValueError('Duplicate model rows')
    values = df[METRICS].apply(pd.to_numeric, errors='raise')
    if not np.isfinite(values.to_numpy()).all():
        raise ValueError('Non-finite metric')
    if (values.MSE < 0).any():
        raise ValueError('Negative MSE')
    if ((values[['Pearson','Spearman']] < -1) | (values[['Pearson','Spearman']] > 1)).any().any():
        raise ValueError('Correlation outside [-1,1]')
    if ((values.CI < 0) | (values.CI > 1)).any():
        raise ValueError('CI outside [0,1]')
    return True

def audit(root):
    base=root/'results/reference'
    cold=pd.read_csv(base/'cold/final_comparison_cold.csv')
    old=pd.read_csv(base/'cold/results_cold_overall.csv')
    scaffold=pd.read_csv(base/'scaffold/results_scaffold_split.csv')
    for df in [cold,old,scaffold]: validate(df)
    merged=old.merge(cold,on='Model',suffixes=('_alternate','_final'))
    discrepancies=[]
    for _,r in merged.iterrows():
        for metric in METRICS:
            if not np.isclose(r[metric+'_alternate'],r[metric+'_final'],atol=1e-12,rtol=0):
                discrepancies.append({'Model':r['Model'],'metric':metric,'alternate':r[metric+'_alternate'],'final':r[metric+'_final']})
    checks={}
    for name in ['mlp','cnn']:
        one=pd.read_csv(base/f'cold/results_{name}_cold.csv')
        validate(one)
        ref=cold.set_index('Model').loc[one.iloc[0]['Model'],METRICS].to_numpy(dtype=float)
        checks[name]=bool(np.allclose(one[METRICS].iloc[0].to_numpy(dtype=float),ref))
    per=pd.read_csv(base/'cold/results_cold_per_target.csv')
    weighted={}
    for model,g in per.groupby('Model'):
        weighted[model]={'test_rows':int(g.n.sum()),'weighted_MSE':float(np.average(g.MSE,weights=g.n))}
    return {'scope':'Aggregate artifact audit, not independent experimental reproduction',
      'cold_best_MSE_model':str(cold.loc[cold.MSE.idxmin(),'Model']),
      'individual_matches_final':checks,'scaffold_models':scaffold.Model.tolist(),
      'missing_scaffold_models':sorted(set(cold.Model)-set(scaffold.Model)),
      'alternate_vs_final_discrepancies':discrepancies,'per_target_weighted_MSE':weighted,
      'warnings':['Rounded per-target values cannot establish exact equality with an aggregate.',
      'No split IDs, raw predictions, attribution arrays, or docking coordinates were supplied.',
      'Do not interpret Dist_to_crystal_A as RMSD without its calculation definition.']}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); args=parser.parse_args()
    result=audit(args.root); out=args.root/'results/comparison'; out.mkdir(parents=True,exist_ok=True)
    (out/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
    (out/'audit.md').write_text('# Saved-results audit\n\n```json\n'+json.dumps(result,indent=2)+'\n```\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
