# Sample retention and repayment audit

A worked example of my audit, built on public data so anyone can rerun every number.

The retention half uses orders from a UK online retailer. The same cohort method applies to repeat repayments and top ups at pay as you go solar and consumer lending companies.

## What it answers
1. How many new customers buy again, when do the rest drop off, and which first purchase predicts a customer who stays?
2. What is a retained customer worth over twelve months?
3. Can the repayment status data be trusted month to month, and how much does a missed payment raise the risk of default?
4. After a first missed payment, how many customers cure on their own?

## Deliverables
- [`memo/memo.md`](memo/memo.md) the 2 page memo a client receives
- [`notebooks/01_cohort_retention.ipynb`](notebooks/01_cohort_retention.ipynb) cohort retention, revenue retention and cumulative revenue per customer
- [`notebooks/02_repayment_roll_rates.ipynb`](notebooks/02_repayment_roll_rates.ipynb) repayment status, roll rates and cure rates
- [`sql/cohort_retention.sql`](sql/cohort_retention.sql) the cohort logic in SQL, checked against the notebook, so a client team can run it in their warehouse
- `figures/` the charts used in the memo
- `src/audit.py` reusable helpers for cohorts, retention matrices and roll rates

## Run it
```bash
pip install -r requirements.txt
# download the files listed in data/README.md into data/raw/
jupyter notebook notebooks/
```

## Data
Two datasets from the UCI Machine Learning Repository, both under CC BY 4.0. See [data/README.md](data/README.md).
