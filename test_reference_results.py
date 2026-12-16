from pathlib import Path
import importlib.util, unittest
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('audit_results',ROOT/'scripts/audit_results.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class ReferenceResultsTests(unittest.TestCase):
    def test_metric_ranges(self):
        for p in [ROOT/'results/reference/cold/final_comparison_cold.csv',ROOT/'results/reference/scaffold/results_scaffold_split.csv']:
            self.assertTrue(mod.validate(pd.read_csv(p)))
    def test_individual_files_match(self):
        result=mod.audit(ROOT)
        self.assertTrue(all(result['individual_matches_final'].values()))
    def test_scaffold_scope_is_explicit(self):
        self.assertEqual(set(mod.audit(ROOT)['missing_scaffold_models']),{'MLP','CNN'})
if __name__=='__main__': unittest.main()
