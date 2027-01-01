import unittest

import matplotlib
matplotlib.use("Agg")

import numpy as np

from sales_marketing_analysis import load_data


class SalesMarketingAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_data()

    def test_sample_data_loads_with_rows(self):
        self.assertGreater(len(self.data), 0)
        self.assertTrue(
            {"date", "region", "product", "campaign", "revenue",
             "conversion_rate_pct", "roas"}.issubset(self.data.columns)
        )

    def test_revenue_is_units_times_unit_price(self):
        expected = (
            self.data["units_sold"].to_numpy(dtype=float)
            * self.data["unit_price"].to_numpy(dtype=float)
        )
        np.testing.assert_allclose(
            self.data["revenue"].to_numpy(dtype=float), expected
        )

    def test_conversion_rate_is_calculated_safely(self):
        visits = self.data["website_visits"].to_numpy(dtype=float)
        conversions = self.data["conversions"].to_numpy(dtype=float)
        expected = np.divide(
            conversions * 100.0,
            visits,
            out=np.zeros_like(conversions),
            where=visits != 0,
        )
        actual = self.data["conversion_rate_pct"].to_numpy(dtype=float)
        np.testing.assert_allclose(actual, expected)
        self.assertTrue(np.isfinite(actual).all())

    def test_roas_is_missing_when_marketing_spend_is_zero(self):
        zero_spend = self.data["marketing_spend"] == 0
        if zero_spend.any():
            self.assertTrue(self.data.loc[zero_spend, "roas"].isna().all())


if __name__ == "__main__":
    unittest.main()
