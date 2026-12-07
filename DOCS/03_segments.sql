-- Task 4: Cells, Ranking and Bottleneck Patterns

WITH cell_performance AS (
    SELECT
        d.city,
        d.cluster,
        h.band,
        d.cluster || ' - ' || h.band AS cell_label,

        COUNT(*) AS delivered_orders,

        SUM(o.within_sla) AS within_sla_orders,

        ROUND(
            SUM(o.within_sla) * 100.0 / COUNT(*),
            2
        ) AS compliance_pct,

        ROUND(AVG(o.delivery_minutes), 2) AS avg_minutes

    FROM orders o

    INNER JOIN dark_stores d
        ON o.store_id = d.store_id

    INNER JOIN hour_bands h
        ON STRFTIME('%H', o.order_ts) = h.hour_text

    WHERE o.status = 'Delivered'
      AND o.delivery_minutes IS NOT NULL

    GROUP BY
        d.city,
        d.cluster,
        h.band

    HAVING COUNT(*) >= 150
)

SELECT
    *,
    RANK() OVER (
        PARTITION BY city
        ORDER BY compliance_pct ASC
    ) AS rank_in_city,

    RANK() OVER (
        ORDER BY compliance_pct ASC
    ) AS rank_overall

FROM cell_performance

ORDER BY rank_overall;