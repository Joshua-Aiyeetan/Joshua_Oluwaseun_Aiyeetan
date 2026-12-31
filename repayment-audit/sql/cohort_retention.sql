-- Cohort retention in plain SQL (DuckDB dialect).
-- Same logic as src/audit.py, so a client team can rerun it in their warehouse.
-- Expects a table `transactions` with the cleaned columns:
-- customer_id, invoice, invoice_date, quantity, price.

WITH clean AS (
    SELECT
        customer_id,
        date_trunc('month', invoice_date) AS order_month,
        quantity * price AS revenue
    FROM transactions
    WHERE customer_id IS NOT NULL
      AND NOT starts_with(CAST(invoice AS VARCHAR), 'C')
      AND quantity > 0
      AND price > 0
),
first_purchase AS (
    SELECT customer_id, min(order_month) AS cohort
    FROM clean
    GROUP BY customer_id
),
activity AS (
    SELECT
        f.cohort,
        datediff('month', f.cohort, c.order_month) AS age,
        count(DISTINCT c.customer_id) AS active_customers,
        sum(c.revenue) AS revenue
    FROM clean c
    JOIN first_purchase f USING (customer_id)
    GROUP BY 1, 2
)
SELECT
    cohort,
    age,
    active_customers,
    round(active_customers / first_value(active_customers) OVER w, 3) AS customer_retention,
    round(revenue / first_value(revenue) OVER w, 3) AS revenue_retention
FROM activity
WINDOW w AS (PARTITION BY cohort ORDER BY age)
ORDER BY cohort, age;
