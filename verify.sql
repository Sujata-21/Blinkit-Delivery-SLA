-- 1. Count stores
SELECT COUNT(*) AS total_stores
FROM dark_stores;

-- 2. Count hour bands
SELECT COUNT(*) AS total_hour_bands
FROM hour_bands;

-- 3. Count orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- 4. Count orders by status
SELECT status, COUNT(*) AS total_orders
FROM orders
GROUP BY status;
