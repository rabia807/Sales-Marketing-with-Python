import sys
import unittest
from pathlib import Path

# Make the project folder importable even when tests are launched from the
# repository root (for example, by an editor or unittest discovery).
PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from customer_churn import (
    CATEGORICAL_FEATURES,
    NUMERIC_FEATURES,
    TARGET,
    build_model,
    generate_synthetic_data,
)


class CustomerChurnTests(unittest.TestCase):
    def test_generation_is_reproducible(self):
        first = generate_synthetic_data(n_samples=200, seed=11)
        second = generate_synthetic_data(n_samples=200, seed=11)
        self.assertTrue(first.equals(second))

    def test_dataset_schema_and_target(self):
        data = generate_synthetic_data(n_samples=500, seed=9)
        expected = set(NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TARGET])
        self.assertEqual(set(data.columns), expected)
        self.assertEqual(set(data[TARGET].unique()), {0, 1})
        self.assertTrue(data[NUMERIC_FEATURES].notna().all().all())

    def test_pipeline_fits_and_predicts(self):
        data = generate_synthetic_data(n_samples=300, seed=17)
        X = data[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
        y = data[TARGET]
        model = build_model()
        model.fit(X, y)
        predictions = model.predict(X.iloc[:10])
        probabilities = model.predict_proba(X.iloc[:10])
        self.assertEqual(len(predictions), 10)
        self.assertEqual(probabilities.shape, (10, 2))


if __name__ == "__main__":
    unittest.main()
