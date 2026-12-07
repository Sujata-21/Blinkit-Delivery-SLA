-- Task 5: Trend Analysis

-- A. Daily compliance for all 28 days

SELECT
    order_date,
    COUNT(*) AS delivered_orders,
    ROUND(
        SUM(within_sla) * 100.0 / COUNT(delivery_minutes),
        2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
  AND delivery_minutes IS NOT NULL
GROUP BY order_date
ORDER BY order_date;


-- B. Overall compliance for first 7 days

SELECT
    'First 7 Days' AS period,
    ROUND(
        SUM(within_sla) * 100.0 / COUNT(delivery_minutes),
        2
    ) AS compliance_pct
FROM orders
WHERE order_date BETWEEN '2026-10-05' AND '2026-10-11'
  AND delivery_minutes IS NOT NULL;


-- C. Overall compliance for last 7 days

SELECT
    'Last 7 Days' AS period,
    ROUND(
        SUM(within_sla) * 100.0 / COUNT(delivery_minutes),
        2
    ) AS compliance_pct
FROM orders
WHERE order_date BETWEEN '2026-10-26' AND '2026-11-01'
  AND delivery_minutes IS NOT NULL;