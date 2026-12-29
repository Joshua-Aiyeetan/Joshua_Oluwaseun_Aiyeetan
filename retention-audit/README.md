# Sample retention and repayment audit

A worked example of the fixed price Retention and Cohort Audit, built on public data so anyone can rerun it.

**Status: in progress.** The repayment notebook is run on real data and the memo is a first draft. The cohort notebook is waiting on the Online Retail II data.

## What it answers
1. Are newer customer cohorts retaining better or worse than older ones?
2. Where in the customer life does most of the drop happen, and what is it worth?
3. After a first missed payment, how many customers cure, and how fast do the rest roll to default?

## Deliverables
- `memo/memo_draft.md` the 2 page memo a client receives, first draft (PDF to be added)
- `notebooks/01_cohort_retention.ipynb` cohort retention, revenue retention, cumulative revenue per customer
- `notebooks/02_repayment_roll_rates.ipynb` repayment status, roll rates, cure rates
- `sql/cohort_retention.sql` the same cohort logic in SQL, so a client team can run it in their warehouse
- `figures/` charts used in the memo

## Run it
```bash
pip install -r requirements.txt
# download the two files listed in data/README.md into data/raw/
jupyter notebook notebooks/
```

## Data
See [data/README.md](data/README.md). Both datasets are from the UCI Machine Learning Repository under CC BY 4.0.
