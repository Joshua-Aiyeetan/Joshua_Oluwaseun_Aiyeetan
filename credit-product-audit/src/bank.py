"""Helpers for the credit and product depth audit on the PKDD 99 Czech bank data.

Every number in the memo comes from these functions, so the notebooks, the SQL
and the Power BI guide can all be checked against one definition.
"""
from pathlib import Path

import pandas as pd

# Czech codes in the raw files, mapped to plain English labels.
TRANS_TYPE = {"PRIJEM": "credit", "VYDAJ": "debit", "VYBER": "cash withdrawal"}
OPERATION = {
    "VYBER KARTOU": "card withdrawal",
    "VKLAD": "cash deposit",
    "PREVOD Z UCTU": "transfer in",
    "VYBER": "cash withdrawal",
    "PREVOD NA UCET": "transfer out",
}
K_SYMBOL = {
    "POJISTNE": "insurance",
    "SLUZBY": "statement fee",
    "UROK": "interest credited",
    "SANKC. UROK": "penalty interest",
    "SIPO": "household payment",
    "DUCHOD": "pension",
    "UVER": "loan payment",
}
FREQUENCY = {
    "POPLATEK MESICNE": "monthly statement",
    "POPLATEK TYDNE": "weekly statement",
    "POPLATEK PO OBRATU": "statement after each transaction",
}
LOAN_STATUS = {
    "A": "finished, paid",
    "B": "finished, not paid",
    "C": "running, up to date",
    "D": "running, in debt",
}
DATA_END = pd.Timestamp("1998-12-31")
COVER_RULE = 6  # months of payments the average balance must cover


def _yymmdd(s):
    return pd.to_datetime(s.astype(str).str[:6], format="%y%m%d")


def load(raw_dir):
    """Read the eight semicolon separated files and parse dates and codes."""
    raw = Path(raw_dir)
    read = lambda name: pd.read_csv(raw / f"{name}.csv", sep=";", low_memory=False)
    t = {n: read(n) for n in ["account", "card", "client", "disp", "district", "loan", "order", "trans"]}
    t["account"]["date"] = _yymmdd(t["account"]["date"])
    t["account"]["frequency_en"] = t["account"]["frequency"].map(FREQUENCY)
    t["loan"]["date"] = _yymmdd(t["loan"]["date"])
    t["loan"]["status_en"] = t["loan"]["status"].map(LOAN_STATUS)
    t["loan"]["bad"] = t["loan"]["status"].isin(["B", "D"])
    t["card"]["issued"] = _yymmdd(t["card"]["issued"])
    tr = t["trans"]
    tr["date"] = _yymmdd(tr["date"])
    tr["k_symbol"] = tr["k_symbol"].fillna("").str.strip()
    tr["type_en"] = tr["type"].map(TRANS_TYPE)
    tr["operation_en"] = tr["operation"].map(OPERATION)
    tr["k_symbol_en"] = tr["k_symbol"].map(K_SYMBOL)
    return t


def loan_features(t):
    """One row per loan with the account behaviour before and after the loan date.

    Before the loan (all transactions dated before the loan date):
      neg_before    number of transactions that left the balance below zero
      avg_bal_3m    mean balance after each transaction in the 3 months before the loan
      inflow_month  mean monthly credits, interest excluded
    After the loan (transactions on or after the loan date):
      penalty_after number of penalty interest charges, which the bank adds when the balance is negative
    """
    loan = t["loan"].merge(t["account"][["account_id", "date"]].rename(columns={"date": "opened"}), on="account_id")
    tr = t["trans"].merge(loan[["account_id", "date"]].rename(columns={"date": "loan_date"}), on="account_id")
    before = tr[tr["date"] < tr["loan_date"]]
    last3 = before[before["date"] >= before["loan_date"] - pd.DateOffset(months=3)]
    after = tr[tr["date"] >= tr["loan_date"]]

    by = before.groupby("account_id")
    span_months = by["date"].agg(lambda s: (s.max() - s.min()).days / 30.44 + 1)
    credits = before[(before["type"] == "PRIJEM") & (before["k_symbol"] != "UROK")]

    f = loan.set_index("account_id")
    f["neg_before"] = before[before["balance"] < 0].groupby("account_id").size()
    f["avg_bal_3m"] = last3.groupby("account_id")["balance"].mean()
    f["inflow_month"] = credits.groupby("account_id")["amount"].sum() / span_months
    pen = after[after["k_symbol"] == "SANKC. UROK"]
    f["penalty_after"] = pen.groupby("account_id").size()
    f["first_penalty"] = pen.groupby("account_id")["date"].min()
    f[["neg_before", "penalty_after"]] = f[["neg_before", "penalty_after"]].fillna(0).astype(int)
    f["balance_cover"] = f["avg_bal_3m"] / f["payments"]
    f["payment_to_inflow"] = f["payments"] / f["inflow_month"]
    f["months_to_penalty"] = (f["first_penalty"] - f["date"]).dt.days / 30.44
    f["mature"] = f["date"] < pd.Timestamp("1998-01-01")
    f["rule"] = "approve"
    f.loc[f["balance_cover"] < COVER_RULE, "rule"] = "thin balance cover"
    f.loc[f["neg_before"] > 0, "rule"] = "negative balance before loan"
    holders = t["disp"].merge(t["card"], on="disp_id")["account_id"].unique()
    f["has_card"] = f.index.isin(holders)
    return f.reset_index()


def cover_band(x):
    return pd.cut(x, [-float("inf"), 3, 6, 10, 20, float("inf")],
                  labels=["under 3", "3 to 6", "6 to 10", "10 to 20", "20 or more"], right=False)
