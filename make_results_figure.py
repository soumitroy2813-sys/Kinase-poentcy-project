"""Plot the supplied final cold-drug MSE table, without claiming retraining."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

root=Path(__file__).resolve().parents[1]
df=pd.read_csv(root/'results/reference/cold/final_comparison_cold.csv').sort_values('MSE')
fig,ax=plt.subplots(figsize=(8,4.5))
colors=['#208a87' if m=='MLP' else '#46688a' for m in df.Model]
bars=ax.bar(df.Model,df.MSE,color=colors)
ax.bar_label(bars,fmt='%.3f',padding=3)
ax.set_ylabel('Test MSE (pIC50 squared)'); ax.set_title('Reported cold-drug comparison')
ax.set_ylim(0,df.MSE.max()*1.18); ax.spines[['top','right']].set_visible(False)
fig.text(.5,.01,'Source: final_comparison_cold.csv; uploaded reference snapshot',ha='center',fontsize=8)
fig.tight_layout(rect=(0,.03,1,1)); out=root/'figures/generated'; out.mkdir(parents=True,exist_ok=True)
fig.savefig(out/'cold_drug_mse.png',dpi=180); plt.close(fig)
