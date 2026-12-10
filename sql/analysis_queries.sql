
-- ============================================================
-- RETAIL DATA PLATFORM: BUSINESS ANALYSIS AND VALIDATION
-- ============================================================


-- QUESTION 1:
-- What are the monthly sales revenue and order metrics?


SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(sales_amount), 2) AS total_sales_revenue,
    ROUND(
        SUM(
            CASE
                WHEN order_status = 'completed' THEN sales_amount
                ELSE 0
            END
        ), 2
    ) AS completed_sales_revenue
FROM analytics.fact_order_items
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;


-- QUESTION 2:
-- Which products generate the highest sales revenue?

SELECT
    p.product_id,
    p.product_name,
    p.category_name,
    SUM(f.quantity) AS units_sold,
    COUNT(DISTINCT f.order_id) AS number_of_orders,
    ROUND(SUM(f.sales_amount), 2) AS total_revenue
FROM analytics.fact_order_items f
JOIN analytics.dim_product p
    ON f.product_key = p.product_key
GROUP BY
    p.product_id,
    p.product_name,
    p.category_name
ORDER BY total_revenue DESC
LIMIT 10;


-- QUESTION 3:
-- Which product categories perform best?

SELECT
    p.category_name,
    COUNT(DISTINCT p.product_id) AS products_sold,
    SUM(f.quantity) AS units_sold,
    COUNT(DISTINCT f.order_id) AS number_of_orders,
    ROUND(SUM(f.sales_amount), 2) AS total_revenue
FROM analytics.fact_order_items f
JOIN analytics.dim_product p
    ON f.product_key = p.product_key
GROUP BY p.category_name
ORDER BY total_revenue DESC;


-- QUESTION 4:
-- Who are the highest-value customers?

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.quantity) AS total_units_purchased,
    ROUND(SUM(f.sales_amount), 2) AS total_customer_revenue,
    ROUND(
        SUM(f.sales_amount)
        / NULLIF(COUNT(DISTINCT f.order_id), 0),
        2
    ) AS average_order_value
FROM analytics.fact_order_items f
JOIN analytics.dim_customer c
    ON f.customer_key = c.customer_key
WHERE c.is_current = TRUE
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name
ORDER BY total_customer_revenue DESC
LIMIT 20;


-- QUESTION 5:
-- What are the payment and order status patterns?

SELECT
    o.status AS order_status,
    p.payment_status,
    p.payment_method,
    COUNT(p.payment_id) AS payment_attempts,
    COUNT(DISTINCT o.order_id) AS number_of_orders,
    ROUND(SUM(p.amount), 2) AS total_payment_amount
FROM staging.payments p
JOIN staging.orders o
    ON p.order_id = o.order_id
GROUP BY
    o.status,
    p.payment_status,
    p.payment_method
ORDER BY
    o.status,
    p.payment_status,
    total_payment_amount DESC