"""Helpers for the sample retention audit.

Every function takes a tidy pandas DataFrame and returns a DataFrame, so each
step can be checked in the notebook before moving on.
"""
from __future__ import annotations

import pandas as pd

# Online Retail II ships with slightly different column names across copies.
RENAME = {
    "InvoiceNo": "invoice",
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "UnitPrice": "price",
    "Price": "price",
    "CustomerID": "customer_id",
    "Customer ID": "customer_id",
    "Country": "country",
}


def load_online_retail(path: str) -> pd.DataFrame:
    """Read both sheets of online_retail_II.xlsx (or a CSV export) into one frame."""
    if path.endswith(".csv"):
        df = pd.read_csv(path)
    else:
        sheets = pd.read_excel(path, sheet_name=None)
        df = pd.concat(sheets.values(), ignore_index=True)
    return df.rename(columns=RENAME)


def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Keep completed purchases by known customers.

    Rules (state each one, with its row count, in the memo's method note):
    1. Drop rows with no customer_id (guest checkouts cannot be followed over time).
    2. Drop cancellations (invoice starting with "C") and non positive quantity or price.
    3. Drop exact duplicate rows.
    """
    out = df.copy()
    out = out[out["customer_id"].notna()]
    out = out[~out["invoice"].astype(str).str.startswith("C")]
    out = out[(out["quantity"] > 0) & (out["price"] > 0)]
    out = out.drop_duplicates()
    out["customer_id"] = out["customer_id"].astype(int)
    out["invoice_date"] = pd.to_datetime(out["invoice_date"])
    out["revenue"] = out["quantity"] * out["price"]
    out["order_month"] = out["invoice_date"].dt.to_period("M")
    return out


def add_cohort(df: pd.DataFrame) -> pd.DataFrame:
    """Cohort = month of a customer's first purchase. Age = months since then."""
    out = df.copy()
    first = out.groupby("customer_id")["order_month"].min().rename("cohort")
    out = out.join(first, on="customer_id")
    out["age"] = (out["order_month"] - out["cohort"]).apply(lambda d: d.n)
    return out


def retention_matrix(df: pd.DataFrame, value: str = "customers") -> pd.DataFrame:
    """Cohort by age table.

    value="customers": share of the cohort that bought again in that month.
    value="revenue": revenue in that month as a share of the cohort's month 0 revenue.
    """
    if value == "customers":
        counts = df.groupby(["cohort", "age"])["customer_id"].nunique().unstack(fill_value=0)
    elif value == "revenue":
        counts = df.groupby(["cohort", "age"])["revenue"].sum().unstack(fill_value=0)
    else:
        raise ValueError("value must be 'customers' or 'revenue'")
    return counts.div(counts[0], axis=0)


def cohort_sizes(df: pd.DataFrame) -> pd.Series:
    return df[df["age"] == 0].groupby("cohort")["customer_id"].nunique().rename("new_customers")


def cumulative_revenue_per_customer(df: pd.DataFrame) -> pd.DataFrame:
    """Cumulative revenue per acquired customer by cohort age, the input to a simple LTV view."""
    rev = df.groupby(["cohort", "age"])["revenue"].sum().unstack(fill_value=0).cumsum(axis=1)
    return rev.div(cohort_sizes(df), axis=0)


STATUS_BUCKETS = ["current", "1m_late", "2m_late", "3m_plus_late"]


def bucket_status(s: pd.Series) -> pd.Series:
    """Repayment status code to bucket. Codes -2, -1 and 0 all count as current."""
    return pd.cut(s, bins=[-10, 0, 1, 2, 100], labels=STATUS_BUCKETS)


def roll_counts(pay_status: pd.DataFrame, from_col: str, to_col: str) -> pd.DataFrame:
    """Customer counts moving between status buckets from one month to the next."""
    t = pd.crosstab(bucket_status(pay_status[from_col]), bucket_status(pay_status[to_col]))
    return t.reindex(index=STATUS_BUCKETS, columns=STATUS_BUCKETS, fill_value=0)


def roll_rates(pay_status: pd.DataFrame, from_col: str, to_col: str) -> pd.DataFrame:
    """Transition matrix of repayment status between two months.

    Rows are the earlier month, columns the later month, values are row shares.
    """
    c = roll_counts(pay_status, from_col, to_col)
    return c.div(c.sum(axis=1).replace(0, float("nan")), axis=0)


def pooled_roll_rates(pay_status: pd.DataFrame, months: list[str]) -> pd.DataFrame:
    """Roll rates pooled over consecutive month pairs, weighted by customer counts.

    months must be in time order, oldest first.
    """
    total = sum(roll_counts(pay_status, a, b) for a, b in zip(months[:-1], months[1:]))
    return total.div(total.sum(axis=1).replace(0, float("nan")), axis=0)
