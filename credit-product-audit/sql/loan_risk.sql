-- Loan risk features and rule outcome, one row per loan.
-- Written for DuckDB reading the raw files in data/raw/. In a warehouse, swap the
-- read_csv calls for your loan and transaction tables. The output matches
-- notebooks/01_loan_risk.ipynb exactly.

WITH trans AS (
    SELECT account_id,
           strptime(substr(CAST(date AS VARCHAR), 1, 6), '%y%m%d')::DATE AS txn_date,
           type, amount, balance,
           trim(coalesce(k_symbol, '')) AS k_symbol
    FROM read_csv('data/raw/trans.csv', delim = ';', header = true)
),
loan AS (
    SELECT loan_id, account_id,
           strptime(substr(CAST(date AS VARCHAR), 1, 6), '%y%m%d')::DATE AS loan_date,
           amount, duration, payments, status,
           status IN ('B', 'D') AS bad
    FROM read_csv('data/raw/loan.csv', delim = ';', header = true)
),
before_loan AS (
    SELECT l.loan_id,
           count(*) FILTER (WHERE t.balance < 0) AS neg_before,
           avg(t.balance) FILTER (WHERE t.txn_date >= l.loan_date - INTERVAL 3 MONTH) AS avg_bal_3m
    FROM loan l
    JOIN trans t ON t.account_id = l.account_id AND t.txn_date < l.loan_date
    GROUP BY l.loan_id
),
after_loan AS (
    SELECT l.loan_id,
           count(*) FILTER (WHERE t.k_symbol = 'SANKC. UROK') AS penalty_after
    FROM loan l
    JOIN trans t ON t.account_id = l.account_id AND t.txn_date >= l.loan_date
    GROUP BY l.loan_id
),
features AS (
    SELECT l.*,
           b.neg_before,
           b.avg_bal_3m,
           b.avg_bal_3m / l.payments AS balance_cover,
           coalesce(a.penalty_after, 0) AS penalty_after,
           l.loan_date < DATE '1998-01-01' AS mature,
           CASE WHEN b.neg_before > 0 THEN 'negative balance before loan'
                WHEN b.avg_bal_3m / l.payments < 6 THEN 'thin balance cover'
                ELSE 'approve' END AS rule
    FROM loan l
    JOIN before_loan b USING (loan_id)
    LEFT JOIN after_loan a USING (loan_id)
)
SELECT * FROM features;

-- Rule summary on mature loans (the memo's table):
-- SELECT rule, count(*) AS loans, sum(bad::INT) AS bad, round(avg(bad::INT), 3) AS bad_rate
-- FROM features WHERE mature GROUP BY rule ORDER BY loans;
