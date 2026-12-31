# Sample credit and product depth audit

A worked example of my audit on consumer banking data: which borrowers repay, what a simple rule would have saved, and where the growth is among customers who already bank with you. Built on public data, so anyone can rerun every number.

The data comes from a Czech retail bank: 4,500 accounts, 1.06 million transactions, 892 cards and 682 loans from 1993 to 1998. The same steps apply to wallet, lending and pay as you go repayment data.

## What it answers
1. Which signals in a customer's own account history separate good loans from bad ones?
2. What would two simple rules have changed, in bad loans removed and good loans lost?
3. Can collections spot a loan going wrong early from data the bank already has?
4. How many existing customers look like good borrowers but have no loan, and where is card adoption stuck?

## Headline results
- Two rules cut bad loans from 72 to 24 and the bad rate from 13.7% to 5.7%, while turning away 12% of good loans.
- Penalty interest for a negative balance appears on 64 of 76 bad loans and 6 of 606 good ones.
- 2,618 customers without a loan already pass both rules, 3.8 times the current loan book.

## Deliverables
- [`memo/memo.md`](memo/memo.md) the 2 page memo a client receives
- [`notebooks/01_loan_risk.ipynb`](notebooks/01_loan_risk.ipynb) loan risk signals, the two rules, a check on later loans and the collections trigger
- [`notebooks/02_product_depth.ipynb`](notebooks/02_product_depth.ipynb) cards, loans and the cross sell pool
- [`sql/loan_risk.sql`](sql/loan_risk.sql) the loan features and rules in SQL, checked against the notebook, so a client team can run it in their warehouse
- `figures/` the charts used in the memo
- `src/bank.py` loading, code translation and loan features

## Run it
```bash
pip install -r requirements.txt
# put the eight files listed in data/README.md into data/raw/
jupyter notebook notebooks/
```

## Data
The PKDD 99 Czech bank dataset. See [data/README.md](data/README.md).
