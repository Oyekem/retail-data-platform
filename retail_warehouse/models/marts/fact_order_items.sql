{{ config(
    materialized='incremental',
    unique_key='order_item_id'
) }}

SELECT
    oi.order_item_id,
    o.order_id,

    dc.customer_key,
    dp.product_key,

    TO_CHAR(o.order_date::DATE, 'YYYYMMDD')::INTEGER
        AS order_date_key,

    oi.quantity,
    oi.unit_price,
    oi.discount_pct,

    ROUND(
        (
            oi.quantity::NUMERIC
            * oi.unit_price::NUMERIC
            * (1 - COALESCE(oi.discount_pct, 0)::NUMERIC / 100)
        ),
        2
    ) AS sales_amount,

    o.status AS order_status,

    o.order_date,
    oi.created_at,

    GREATEST(oi.updated_at, o.updated_at) AS updated_at

FROM {{ ref('stg_order_items') }} oi

INNER JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id

LEFT JOIN {{ ref('dim_customer') }} dc
    ON o.customer_id = dc.customer_id
    AND dc.is_current = TRUE

LEFT JOIN {{ ref('dim_product') }} dp
    ON oi.product_id = dp.product_id
    AND dp.is_current = TRUE

{% if is_incremental() %}
WHERE GREATEST(oi.updated_at, o.updated_at) >= (
    SELECT COALESCE(
        MAX(updated_at),
        TIMESTAMP '1900-01-01'
    ) - INTERVAL '30 days'
    FROM {{ this }}
)
{% endif %}