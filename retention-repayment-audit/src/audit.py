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


def load_online_retail_csvs(paths: list[str]) -> pd.DataFrame:
    """Read the yearly CSV exports of Online Retail II into one frame.

    The two yearly sheets overlap for the first days of December 2010, so rows
    from a later file are kept only after the last timestamp of the earlier one.
    Invoice and StockCode are read as text, with any trailing ".0" from Excel removed.
    """
    frames = []
    for path in paths:
        df = pd.read_csv(path, dtype={"Invoice": str, "StockCode": str})
        for col in ["Invoice", "StockCode"]:
            df[col] = df[col].str.replace(r"\.0$", "", regex=True)
        df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
        frames.append(df)
    frames.sort(key=lambda d: d["InvoiceDate"].min())
    out = [frames[0]]
    for df in frames[1:]:
        cutoff = out[-1]["InvoiceDate"].max()
        out.append(df[df["InvoiceDate"] > cutoff])
    return pd.concat(out, ignore_index=True).rename(columns=RENAME)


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


def cancellation_lines(df: pd.DataFrame) -> pd.DataFrame:
    """Cancellation lines (invoice starting with "C") by known customers, as negative revenue.

    These are kept apart from purchases. They never count as activity, but they
    are subtracted from revenue in the month they happen, so revenue is net.
    """
    out = df[df["customer_id"].notna() & df["invoice"].astype(str).str.startswith("C")].copy()
    out = out[out["price"] > 0].drop_duplicates()
    out["customer_id"] = out["customer_id"].astype(int)
    out["invoice_date"] = pd.to_datetime(out["invoice_date"])
    out["revenue"] = out["quantity"] * out["price"]
    out["order_month"] = out["invoice_date"].dt.to_period("M")
    return out


def net_revenue_lines(purchases: pd.DataFrame, cancellations: pd.DataFrame) -> pd.DataFrame:
    """Purchases plus cancellations, with each cancellation placed in its customer's cohort.

    purchases must already have cohort and age. Cancellations by customers with no
    purchase, before the customer's first purchase month, or after the last purchase
    month in the data are left out, because they reverse orders outside the window.
    """
    cohort = purchases.groupby("customer_id")["cohort"].first()
    last = purchases["order_month"].max()
    c = cancellations[cancellations["customer_id"].isin(cohort.index)].copy()
    c["cohort"] = c["customer_id"].map(cohort)
    c["age"] = (c["order_month"] - c["cohort"]).apply(lambda d: d.n)
    c = c[(c["age"] >= 0) & (c["order_month"] <= last)]
    cols = ["customer_id", "order_month", "cohort", "age", "revenue"]
    return pd.concat([purchases[cols], c[cols]], ignore_index=True)


def add_cohort(df: pd.DataFrame) -> pd.DataFrame:
    """Cohort = month of a customer's first purchase. Age = months since then."""
    out = df.copy()
    first = out.groupby("customer_id")["order_month"].min().rename("cohort")
    out = out.join(first, on="customer_id")
    out["age"] = (out["order_month"] - out["cohort"]).apply(lambda d: d.n)
    return out


def _mask_unobserved(table: pd.DataFrame, last_month: pd.Period) -> pd.DataFrame:
    """Blank out cohort ages that fall after the last month in the data."""
    out = table.astype(float).copy()
    for cohort in out.index:
        max_age = (last_month - cohort).n
        out.loc[cohort, [a for a in out.columns if a > max_age]] = float("nan")
    return out


def retention_matrix(df: pd.DataFrame, value: str = "customers") -> pd.DataFrame:
    """Cohort by age table.

    value="customers": share of the cohort that bought again in that month.
    value="revenue": revenue in that month as a share of the cohort's month 0 revenue.
    Ages after the last month in the data are left blank, not zero.
    """
    if value == "customers":
        counts = df.groupby(["cohort", "age"])["customer_id"].nunique().unstack(fill_value=0)
    elif value == "revenue":
        counts = df.groupby(["cohort", "age"])["revenue"].sum().unstack(fill_value=0)
    else:
        raise ValueError("value must be 'customers' or 'revenue'")
    return _mask_unobserved(counts.div(counts[0], axis=0), df["order_month"].max())


def weighted_average(table: pd.DataFrame, sizes: pd.Series, ages: list[int]) -> pd.Series:
    """Average of each age column across cohorts, weighted by cohort size, observed cells only."""
    out = {}
    for a in ages:
        col = table[a].dropna()
        w = sizes.loc[col.index]
        out[a] = (col * w).sum() / w.sum()
    return pd.Series(out)


def cohort_sizes(df: pd.DataFrame) -> pd.Series:
    return df[df["age"] == 0].groupby("cohort")["customer_id"].nunique().rename("new_customers")


def cumulative_revenue_per_customer(df: pd.DataFrame) -> pd.DataFrame:
    """Cumulative revenue per acquired customer by cohort age, the input to a simple LTV view."""
    rev = df.groupby(["cohort", "age"])["revenue"].sum().unstack(fill_value=0).cumsum(axis=1)
    return _mask_unobserved(rev.div(cohort_sizes(df), axis=0), df["order_month"].max())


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
