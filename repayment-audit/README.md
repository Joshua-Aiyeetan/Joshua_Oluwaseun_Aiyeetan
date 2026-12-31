# Sample repayment audit

A worked example of my audit, built on public data so anyone can rerun every number.

## What it answers
1. Can the repayment status data be trusted month to month?
2. How much does a missed payment raise the risk of default?
3. After a first missed payment, how many customers cure on their own, and how fast do the rest fall further behind?

## Deliverables
- [`memo/memo.md`](memo/memo.md) the 2 page memo a client receives
- [`notebooks/02_repayment_roll_rates.ipynb`](notebooks/02_repayment_roll_rates.ipynb) the analysis behind every number in the memo
- `figures/` the charts used in the memo
- `src/audit.py` reusable helpers for roll rates and status buckets

## Run it
```bash
pip install -r requirements.txt
# download the credit card file listed in data/README.md into data/raw/
jupyter notebook notebooks/02_repayment_roll_rates.ipynb
```

## Data
Default of Credit Card Clients from the UCI Machine Learning Repository, under CC BY 4.0. See [data/README.md](data/README.md).
