import sqlite3
import csv

conn = sqlite3.connect("blinkit_sla.db")
cursor = conn.cursor()

# 1. Cluster band cells
queries = {
    "cluster_band_cells.csv": """
        WITH cells AS (
            SELECT
                d.city,
                d.cluster,
                h.band,
                d.cluster || ' - ' || h.band AS cell_label,
                COUNT(*) AS delivered_orders,
                SUM(o.within_sla) AS within_sla_orders,
                ROUND(SUM(o.within_sla) * 100.0 / COUNT(*), 2)
                    AS compliance_pct,
                ROUND(AVG(o.delivery_minutes), 2) AS avg_minutes
            FROM orders o
            JOIN dark_stores d ON o.store_id = d.store_id
            JOIN hour_bands h
              ON STRFTIME('%H', o.order_ts) = h.hour_text
            WHERE o.status = 'Delivered'
              AND o.delivery_minutes IS NOT NULL
            GROUP BY d.city, d.cluster, h.band
            HAVING COUNT(*) >= 150
        )
        SELECT *,
            RANK() OVER (ORDER BY compliance_pct ASC) AS rank_overall
        FROM cells
        ORDER BY rank_overall
    """,

    # 2. Daily compliance
    "daily_compliance.csv": """
        SELECT
            order_date,
            COUNT(*) AS delivered_orders,
            ROUND(
                SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2
            ) AS compliance_pct
        FROM orders
        WHERE status = 'Delivered'
          AND delivery_minutes IS NOT NULL
        GROUP BY order_date
        ORDER BY order_date
    """,

    # 3. Category compliance
    "category_compliance.csv": """
        SELECT
            category,
            COUNT(*) AS delivered_orders,
            ROUND(
                SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2
            ) AS compliance_pct
        FROM orders
        WHERE status = 'Delivered'
          AND delivery_minutes IS NOT NULL
        GROUP BY category
        ORDER BY compliance_pct ASC
    """,

    # 4. KPI summary
    "kpi_summary.csv": """
        SELECT
            ROUND(
                SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2
            ) AS overall_compliance_pct,

            ROUND(
                SUM(CASE WHEN order_date BETWEEN '2026-10-05'
                    AND '2026-10-11' THEN within_sla ELSE 0 END)
                * 100.0 /
                SUM(CASE WHEN order_date BETWEEN '2026-10-05'
                    AND '2026-10-11' THEN 1 ELSE 0 END), 2
            ) AS first_7_days_pct,

            ROUND(
                SUM(CASE WHEN order_date BETWEEN '2026-10-26'
                    AND '2026-11-01' THEN within_sla ELSE 0 END)
                * 100.0 /
                SUM(CASE WHEN order_date BETWEEN '2026-10-26'
                    AND '2026-11-01' THEN 1 ELSE 0 END), 2
            ) AS last_7_days_pct

        FROM orders
        WHERE status = 'Delivered'
          AND delivery_minutes IS NOT NULL
    """,

    # 5. Focus delivery minutes
    "focus_delivery_minutes.csv": """
        WITH cells AS (
            SELECT
                d.city,
                d.cluster,
                h.band,
                ROUND(
                    SUM(o.within_sla) * 100.0 / COUNT(*), 2
                ) AS compliance_pct
            FROM orders o
            JOIN dark_stores d ON o.store_id = d.store_id
            JOIN hour_bands h
              ON STRFTIME('%H', o.order_ts) = h.hour_text
            WHERE o.status = 'Delivered'
              AND o.delivery_minutes IS NOT NULL
            GROUP BY d.city, d.cluster, h.band
            HAVING COUNT(*) >= 150
        ),
        ranked AS (
            SELECT *,
                RANK() OVER (
                    PARTITION BY city ORDER BY compliance_pct ASC
                ) AS rank_in_city,
                RANK() OVER (
                    ORDER BY compliance_pct ASC
                ) AS rank_overall
            FROM cells
        ),
        focus AS (
            SELECT city, cluster, band
            FROM ranked
            WHERE rank_in_city = 1
               OR rank_overall = (
                   SELECT MAX(rank_overall) FROM ranked
               )
        )
        SELECT
            o.order_id,
            d.city,
            d.cluster,
            h.band,
            o.delivery_minutes
        FROM orders o
        JOIN dark_stores d ON o.store_id = d.store_id
        JOIN hour_bands h
          ON STRFTIME('%H', o.order_ts) = h.hour_text
        JOIN focus f
          ON d.city = f.city
         AND d.cluster = f.cluster
         AND h.band = f.band
        WHERE o.status = 'Delivered'
          AND o.delivery_minutes IS NOT NULL
        ORDER BY d.cluster, h.band, o.order_id
    """
}

# Export all five CSV files
for filename, query in queries.items():
    cursor.execute(query)
    rows = cursor.fetchall()

    columns = [description[0] for description in cursor.description]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(filename, ":", len(rows), "rows exported")

conn.close()

print("All five CSV files exported successfully!")