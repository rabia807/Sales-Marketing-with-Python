# Customer Churn Analysis with Python

A reproducible classification project that investigates customer churn patterns using a clearly labelled synthetic dataset. The workflow covers data generation, exploratory summaries, a train/test split, a baseline comparison, logistic regression, evaluation metrics, and a feature-association report.

> **Data transparency:** This project generates synthetic demonstration data. It does not contain real customer records and its metrics must not be presented as evidence about an actual company.

## Business question

Can customer attributes such as contract type, tenure, service usage, support contacts, payment history, and automatic payments help identify customers who may be more likely to churn in a simulated setting?

## Workflow

1. Generate a reproducible synthetic dataset with a fixed random seed.
2. Inspect churn prevalence and key group summaries.
3. Split observations into training and test sets using stratification.
4. Compare a majority-class baseline with a logistic regression pipeline.
5. Evaluate held-out predictions using accuracy, precision, recall, F1, ROC-AUC, and a confusion matrix.
6. Review model coefficients as associations within this simulated dataset, not causal effects.

## Tools

Python, pandas, NumPy, scikit-learn, and Matplotlib.

## Run locally

From the project folder:

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and run:

```bash
pip install -r requirements.txt
python customer_churn.py
```

## Run the unit tests

From the **repository root**:

```bash
python -m pip install -r customer-churn-analysis/requirements.txt
python -m unittest discover -s customer-churn-analysis -p "test_*.py" -v
```

Or, from inside the `customer-churn-analysis` folder:

```bash
python -m pip install -r requirements.txt
python -m unittest -v
```

The tests check that synthetic data generation is reproducible, the dataset schema and target are valid, and the model pipeline can fit and return predictions.

## Generated outputs

Running `python customer_churn.py` creates:

- `data/customer_churn_synthetic.csv` — generated synthetic dataset
- `outputs/evaluation_metrics.json` — held-out model metrics
- `outputs/confusion_matrix.png` — confusion matrix visualization
- `outputs/feature_coefficients.csv` — logistic-regression coefficients

## Model evaluation

The script reports:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion matrix

A majority-class classifier is included as a simple baseline. Do not select a model using accuracy alone, especially when classes are imbalanced. Review precision and recall in the context of the intended use case.

## Limitations and responsible use

- The data are synthetic and the patterns are programmed for demonstration.
- Results do not represent real customer behaviour or expected business performance.
- Logistic-regression coefficients describe associations learned from this simulated data; they do not establish causality.
- A real deployment would require suitable, consented data, privacy controls, temporal validation, calibration checks, fairness analysis, and business review.
- A model score should support investigation, not automatically determine how an individual customer is treated.

## Author

Rabia Bashir — M.Phil. Statistics | Data Analytics & Statistical Modelling

[GitHub profile](https://github.com/rabia807)
