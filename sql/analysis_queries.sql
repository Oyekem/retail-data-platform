/* ============================================================
   PART E: FIVE REQUIRED BUSINESS QUESTIONS
   Warehouse: retail_data_platform
   Schema: analytics
   ============================================================ */


/* ------------------------------------------------------------
   QUESTION 1
   What is the monthly revenue, and how does it compare with
   the previous month?

   Requirements: CTE and LAG()
   Revenue basis: completed orders only.
   ------------------------------------------------------------ */

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date)::date AS revenue_month,
        SUM(sales_amount) AS monthly_revenue,
        COUNT(DISTINCT order_id) AS completed_orders
    FROM analytics.fact_order_items
    WHERE LOWER(TRIM(order_status)) = 'completed'
    GROUP BY DATE_TRUNC('month', order_date)::date
),
revenue_comparison AS (
    SELECT
        revenue_month,
        monthly_revenue,
        completed_orders,
        LAG(monthly_revenue) OVER (
            ORDER BY revenue_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)
SELECT
    revenue_month,
    ROUND(monthly_revenue, 2) AS monthly_revenue,
    completed_orders,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(
        monthly_revenue - previous_month_revenue,
        2
    ) AS revenue_change,
    ROUND(
        100.0 * (monthly_revenue - previous_month_revenue)
        / NULLIF(previous_month_revenue, 0),
        2
    ) AS revenue_change_pct
FROM revenue_comparison
ORDER BY revenue_month;


/* ------------------------------------------------------------
   QUESTION 2
   What are the top 5 products by revenue within each category?

   Requirement: Window function and ranking.
   Revenue basis: completed orders only.
   ------------------------------------------------------------ */

WITH product_revenue AS (
    SELECT
        p.category_name,
        p.product_name,
        p.product_id,
        SUM(f.sales_amount) AS total_revenue
    FROM analytics.fact_order_items AS f
    INNER JOIN analytics.dim_product AS p
        ON f.product_key = p.product_key
    WHERE LOWER(TRIM(f.order_status)) = 'completed'
    GROUP BY
        p.category_name,
        p.product_name,
        p.product_id
),
ranked_products AS (
    SELECT
        category_name,
        product_name,
        product_id,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category_name
            ORDER BY total_revenue DESC, product_name
        ) AS product_rank
    FROM product_revenue
)
SELECT
    category_name,
    product_rank,
    product_id,
    product_name,
    ROUND(total_revenue, 2) AS total_revenue
FROM ranked_products
WHERE product_rank <= 5
ORDER BY category_name, product_rank;



/* ------------------------------------------------------------
   QUESTION 3
   What is each customer's lifetime value, and which tier
   (Gold, Silver, Bronze) are they in?

   Requirement: CASE or NTILE().
   Revenue basis: completed orders only.
   ------------------------------------------------------------ */

WITH customer_sales AS (
    SELECT
        c.customer_id,
        SUM(f.sales_amount) AS lifetime_value
    FROM analytics.fact_order_items AS f
    INNER JOIN analytics.dim_customer AS c
        ON f.customer_key = c.customer_key
    WHERE LOWER(TRIM(f.order_status)) = 'completed'
    GROUP BY c.customer_id
),
customer_lifetime_value AS (
    SELECT
        c.customer_id,
        c.first_name,
        c.last_name,
        COALESCE(cs.lifetime_value, 0) AS lifetime_value
    FROM analytics.dim_customer AS c
    LEFT JOIN customer_sales AS cs
        ON c.customer_id = cs.customer_id
    WHERE c.is_current = TRUE
),
customer_tiers AS (
    SELECT
        customer_id,
        first_name,
        last_name,
        lifetime_value,
        NTILE(3) OVER (
            ORDER BY lifetime_value DESC
        ) AS value_group
    FROM customer_lifetime_value
)
SELECT
    customer_id,
    first_name,
    last_name,
    ROUND(lifetime_value, 2) AS lifetime_value,
    CASE value_group
        WHEN 1 THEN 'Gold'
        WHEN 2 THEN 'Silver'
        WHEN 3 THEN 'Bronze'
    END AS customer_tier
FROM customer_tiers
ORDER BY lifetime_value DESC;



/* ------------------------------------------------------------
   QUESTION 4
   What is the payment success rate by payment method?

   Requirement: Aggregation and percentage calculation.
   ------------------------------------------------------------ */

SELECT
    COALESCE(
        NULLIF(LOWER(TRIM(payment_method)), ''),
        'unknown'
    ) AS payment_method,
    COUNT(DISTINCT payment_id) AS total_payment_attempts,
    COUNT(DISTINCT payment_id) FILTER (
        WHERE LOWER(TRIM(payment_status))
              IN ('success', 'successful')
    ) AS successful_payments,
    ROUND(
        100.0 * COUNT(DISTINCT payment_id) FILTER (
            WHERE LOWER(TRIM(payment_status))
                  IN ('success', 'successful')
        )
        / NULLIF(COUNT(DISTINCT payment_id), 0),
        2
    ) AS success_rate_pct
FROM analytics.stg_payments
GROUP BY
    COALESCE(
        NULLIF(LOWER(TRIM(payment_method)), ''),
        'unknown'
    )
ORDER BY success_rate_pct DESC;



/* ------------------------------------------------------------
   QUESTION 5
   How many customers are new versus returning each month?

   New customer: first completed purchase occurs in that month.
   Returning customer: has a completed purchase in a later
   month than their first completed purchase.
   ------------------------------------------------------------ */

WITH customer_months AS (
    SELECT DISTINCT
        c.customer_id,
        DATE_TRUNC('month', f.order_date)::date AS purchase_month
    FROM analytics.fact_order_items AS f
    INNER JOIN analytics.dim_customer AS c
        ON f.customer_key = c.customer_key
    WHERE LOWER(TRIM(f.order_status)) = 'completed'
),
first_purchase AS (
    SELECT
        customer_id,
        MIN(purchase_month) AS first_purchase_month
    FROM customer_months
    GROUP BY customer_id
),
monthly_customer_types AS (
    SELECT
        cm.purchase_month,
        cm.customer_id,
        fp.first_purchase_month,
        CASE
            WHEN cm.purchase_month = fp.first_purchase_month
                THEN 'New'
            ELSE 'Returning'
        END AS customer_type
    FROM customer_months AS cm
    INNER JOIN first_purchase AS fp
        ON cm.customer_id = fp.customer_id
)
SELECT
    purchase_month,
    COUNT(DISTINCT customer_id) FILTER (
        WHERE customer_type = 'New'
    ) AS new_customers,
    COUNT(DISTINCT customer_id) FILTER (
        WHERE customer_type = 'Returning'
    ) AS returning_customers,
    COUNT(DISTINCT customer_id) AS total_customers
FROM monthly_customer_types
GROUP BY purchase_month
ORDER BY purchase_month;