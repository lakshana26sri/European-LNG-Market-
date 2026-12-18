import unittest
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

class ResultsTests(unittest.TestCase):
    def test_missing_years_not_zeroed(self):
        data=pd.read_csv(ROOT/'outputs/02_import_trends.csv').set_index('year')
        self.assertTrue(pd.isna(data.loc[2019,'lng_mcm']))
        self.assertTrue(pd.isna(data.loc[2020,'lng_mcm']))
        self.assertGreater(data.loc[2021,'lng_mcm'],0)

    def test_named_and_total_reconcile_with_unexplained(self):
        data=pd.read_csv(ROOT/'outputs/06_concentration_bounds.csv')
        self.assertTrue((data.named_mcm <= data.total_mcm*1.001).all())
        self.assertTrue((data.hhi_lower_bound <= data.hhi_upper_bound).all())
        self.assertTrue(data.unexplained_pct.between(0,100).all())

    def test_eu_lng_is_not_added_to_gas(self):
        data=pd.read_csv(ROOT/'outputs/02_import_trends.csv').dropna(subset=['lng_mcm','gas_mcm'])
        self.assertTrue((data.lng_mcm <= data.gas_mcm).all())
        self.assertTrue(((100*data.lng_mcm/data.gas_mcm-data.lng_share_pct).abs()<1e-7).all())

    def test_supplier_total_excluded(self):
        data=pd.read_csv(ROOT/'outputs/03_supplier_concentration.csv',keep_default_na=False)
        self.assertNotIn('TOTAL',set(data.partner))

if __name__=='__main__': unittest.main()
