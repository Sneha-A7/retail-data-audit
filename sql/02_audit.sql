USE cafe_audit;

SELECT COUNT(*) AS total_rows FROM raw_sales;

SELECT COUNT(*) AS duplicate_transaction_ids FROM (
    SELECT transaction_id FROM raw_sales
    GROUP BY transaction_id HAVING COUNT(*) > 1) d;

SELECT
  SUM(item IS NULL OR TRIM(item) = '')                     AS blank_item,
  SUM(item IN ('ERROR','UNKNOWN'))                         AS placeholder_item,
  SUM(quantity IS NULL OR TRIM(quantity) = '')             AS blank_quantity,
  SUM(quantity IN ('ERROR','UNKNOWN'))                     AS placeholder_quantity,
  SUM(price_per_unit IS NULL OR TRIM(price_per_unit) = '') AS blank_price,
  SUM(price_per_unit IN ('ERROR','UNKNOWN'))               AS placeholder_price,
  SUM(total_spent IS NULL OR TRIM(total_spent) = '')       AS blank_total,
  SUM(total_spent IN ('ERROR','UNKNOWN'))                  AS placeholder_total,
  SUM(payment_method IS NULL OR TRIM(payment_method) = '') AS blank_payment,
  SUM(payment_method IN ('ERROR','UNKNOWN'))               AS placeholder_payment,
  SUM(location IS NULL OR TRIM(location) = '')             AS blank_location,
  SUM(location IN ('ERROR','UNKNOWN'))                     AS placeholder_location,
  SUM(transaction_date IS NULL OR TRIM(transaction_date) = '') AS blank_date,
  SUM(transaction_date IN ('ERROR','UNKNOWN'))             AS placeholder_date
FROM raw_sales;

SELECT COUNT(*) AS total_mismatches FROM raw_sales
WHERE quantity REGEXP '^[0-9]+$' AND price_per_unit REGEXP '^[0-9.]+$'
  AND total_spent REGEXP '^[0-9.]+$'
  AND CAST(quantity AS DECIMAL(10,2)) * CAST(price_per_unit AS DECIMAL(10,2))
      <> CAST(total_spent AS DECIMAL(10,2));