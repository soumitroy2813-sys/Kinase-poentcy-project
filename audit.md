# Saved-results audit

```json
{
  "scope": "Aggregate artifact audit, not independent experimental reproduction",
  "cold_best_MSE_model": "MLP",
  "individual_matches_final": {
    "mlp": true,
    "cnn": true
  },
  "scaffold_models": [
    "Ridge",
    "RandomForest",
    "XGBoost"
  ],
  "missing_scaffold_models": [
    "CNN",
    "MLP"
  ],
  "alternate_vs_final_discrepancies": [
    {
      "Model": "Ridge",
      "metric": "MSE",
      "alternate": 0.84,
      "final": 0.825
    },
    {
      "Model": "Ridge",
      "metric": "Pearson",
      "alternate": 0.715,
      "final": 0.718
    },
    {
      "Model": "Ridge",
      "metric": "Spearman",
      "alternate": 0.707,
      "final": 0.716
    },
    {
      "Model": "Ridge",
      "metric": "CI",
      "alternate": 0.759,
      "final": 0.768
    },
    {
      "Model": "RandomForest",
      "metric": "MSE",
      "alternate": 0.62,
      "final": 0.619
    },
    {
      "Model": "RandomForest",
      "metric": "Pearson",
      "alternate": 0.804,
      "final": 0.815
    },
    {
      "Model": "RandomForest",
      "metric": "Spearman",
      "alternate": 0.806,
      "final": 0.82
    },
    {
      "Model": "RandomForest",
      "metric": "CI",
      "alternate": 0.812,
      "final": 0.819
    },
    {
      "Model": "XGBoost",
      "metric": "MSE",
      "alternate": 0.607,
      "final": 0.598
    },
    {
      "Model": "XGBoost",
      "metric": "Pearson",
      "alternate": 0.81,
      "final": 0.812
    },
    {
      "Model": "XGBoost",
      "metric": "Spearman",
      "alternate": 0.807,
      "final": 0.815
    },
    {
      "Model": "XGBoost",
      "metric": "CI",
      "alternate": 0.81,
      "final": 0.815
    }
  ],
  "per_target_weighted_MSE": {
    "RandomForest": {
      "test_rows": 6806,
      "weighted_MSE": 0.6197134880987365
    },
    "Ridge": {
      "test_rows": 6806,
      "weighted_MSE": 0.8398178078166323
    },
    "XGBoost": {
      "test_rows": 6806,
      "weighted_MSE": 0.6068123714369674
    }
  },
  "warnings": [
    "Rounded per-target values cannot establish exact equality with an aggregate.",
    "No split IDs, raw predictions, attribution arrays, or docking coordinates were supplied.",
    "Do not interpret Dist_to_crystal_A as RMSD without its calculation definition."
  ]
}
```
