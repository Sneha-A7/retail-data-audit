CREATE DATABASE IF NOT EXISTS cafe_audit;
USE cafe_audit;

DROP TABLE IF EXISTS raw_sales;
CREATE TABLE raw_sales (
    transaction_id    VARCHAR(20),
    item              VARCHAR(20),
    quantity          VARCHAR(10),
    price_per_unit    VARCHAR(10),
    total_spent       VARCHAR(10),
    payment_method    VARCHAR(20),
    location          VARCHAR(20),
    transaction_date  VARCHAR(10)
);