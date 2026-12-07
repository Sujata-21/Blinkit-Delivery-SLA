-- (a) WHERE: Stores in Mumbai
SELECT *
FROM dark_stores
WHERE city = 'Mumbai';


-- (b) DISTINCT: List of clusters
SELECT DISTINCT cluster
FROM dark_stores;


-- (c) LIKE: Stores whose name starts with Powai
SELECT *
FROM dark_stores
WHERE store_name LIKE 'Powai%';


-- (d) ORDER BY + LIMIT: 5 slowest orders
SELECT *
FROM orders
ORDER BY delivery_minutes DESC, order_id ASC
LIMIT 5;


-- (e) BETWEEN: Orders delivered in 11 to 15 minutes
SELECT *
FROM orders
WHERE status = 'Delivered'
AND delivery_minutes BETWEEN 11 AND 15;


-- (f) IS NULL: Orders with no delivery time
SELECT *
FROM orders
WHERE delivery_minutes IS NULL;


-- (g) Temporary column with alias
SELECT *,
       delivery_minutes - 10 AS minutes_over_sla
FROM orders
WHERE status = 'Delivered';
-- QUERY OUTPUT SUMMARY

-- (a) WHERE: 7 rows returned
-- (b) DISTINCT: 6 rows returned
-- (c) LIKE: 3 rows returned
-- (d) ORDER BY + LIMIT: 5 rows returned
-- (e) BETWEEN: 1079 rows returned
-- (f) IS NULL: 384 rows returned
-- (g) Alias: 5616 rows returned
