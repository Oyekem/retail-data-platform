
{{ config(materialized='table') }}

SELECT
    ROW_NUMBER() OVER (
        ORDER BY p.product_id, p.dbt_valid_from
    ) AS product_key,
    p.product_id,
    p.sku,
    p.product_name,
    c.category_name,
    p.unit_price,
    p.cost_price,
    p.is_active,
    p.dbt_valid_from AS effective_from,
    p.dbt_valid_to AS effective_to,
    CASE
        WHEN p.dbt_valid_to IS NULL THEN TRUE
        ELSE FALSE
    END AS is_current
FROM {{ ref('products_snapshot') }} p
LEFT JOIN {{ ref('stg_categories') }} c
    ON p.category_id = c.category_id
