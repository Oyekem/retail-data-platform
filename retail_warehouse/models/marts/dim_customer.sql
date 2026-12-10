
{{ config(materialized='table') }}

SELECT
    ROW_NUMBER() OVER (
        ORDER BY customer_id, dbt_valid_from
    ) AS customer_key,
    customer_id,
    first_name,
    last_name,
    email,
    phone,
    signup_date,
    is_active,
    dbt_valid_from AS effective_from,
    dbt_valid_to AS effective_to,
    CASE
        WHEN dbt_valid_to IS NULL THEN TRUE
        ELSE FALSE
    END AS is_current
FROM {{ ref('customers_snapshot') }}
