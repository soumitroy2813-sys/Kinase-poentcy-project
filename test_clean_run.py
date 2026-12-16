from pathlib import Path
import json, unittest
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
CR = ROOT / 'results/clean_run'

class CleanRunTests(unittest.TestCase):
    def test_manifest_counts(self):
        d = json.loads((CR / 'manifest/run_manifest.json').read_text())['data']
        self.assertEqual(d['removed_below'] + d['removed_above'], d['raw_rows'] - d['clean_rows'])
        self.assertEqual(sum(d['cold_split'].values()), d['clean_rows'])
        self.assertEqual(sum(d['scaffold_split'].values()), d['clean_rows'])
    def test_feature_shares_sum_to_one(self):
        s = pd.read_csv(CR / 'interpretation/feature_group_share.csv').iloc[0]
        self.assertAlmostEqual(float(s.sum()), 1.0, places=5)
    def test_best_cold_model(self):
        c = pd.read_csv(CR / 'metrics/final_comparison_cold.csv')
        self.assertEqual(c.loc[c.MSE.idxmin(), 'Model'], 'MLP')
    def test_redocking_has_nine_poses_per_setting(self):
        r = pd.read_csv(CR / 'docking/redocking_erlotinib.csv')
        self.assertTrue((r.groupby('Setting').size() == 9).all())
if __name__ == '__main__':
    unittest.main()
