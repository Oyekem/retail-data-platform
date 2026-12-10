
{{ config(materialized='table') }}

WITH date_series AS (
    SELECT generate_series(
        DATE '2020-01-01',
        DATE '2030-12-31',
        INTERVAL '1 day'
    )::DATE AS full_date
)

SELECT
    TO_CHAR(full_date, 'YYYYMMDD')::INTEGER AS date_key,
    full_date,
    EXTRACT(DAY FROM full_date)::INTEGER AS day_number,
    EXTRACT(MONTH FROM full_date)::INTEGER AS month_number,
    TO_CHAR(full_date, 'Month') AS month_name,
    EXTRACT(QUARTER FROM full_date)::INTEGER AS quarter_number,
    EXTRACT(YEAR FROM full_date)::INTEGER AS year_number,
    TO_CHAR(full_date, 'Day') AS day_of_week,
    EXTRACT(ISODOW FROM full_date) IN (6, 7) AS is_weekend
FROM date_series
