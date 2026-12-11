# ETL Pipeline Documentation

## 1. Overview

This project uses an ELT architecture to move data from a transactional PostgreSQL database into a separate data warehouse.

Python handles data extraction and loading, while dbt handles transformations.

The source database is read-only. All data loading and transformation operations take place in the local PostgreSQL warehouse.

## 2. Pipeline Architecture

The pipeline follows these stages:

1. **Source:** Supabase PostgreSQL database, using the `shop` schema.
2. **Extract:** Python connects to the source and reads the required tables.
3. **Load:** Extracted data is loaded into the local PostgreSQL warehouse under the `staging` schema.
4. **Transform:** dbt cleans and standardises staging data, then builds dimensions and fact tables.
5. **Analyse:** SQL queries use the analytics star schema to answer business questions.

### Architecture flow

```text
Supabase PostgreSQL
    shop schema
        |
        | Python extraction
        | Full + incremental
        v
Local PostgreSQL Warehouse
    staging schema
        |
        | dbt transformations
        v
    analytics schema
        |
        | SQL business analysis
        v
    Business Insights
```

## 3. Source Tables

The pipeline extracts seven source tables:

- `categories`
- `customers`
- `addresses`
- `products`
- `orders`
- `order_items`
- `payments`

The source database is accessed using read-only credentials.

## 4. Full and Incremental Loading

### Full extraction

The following tables use full extraction:

- `categories`
- `products`

The Python pipeline retrieves all available source records for these tables and loads them into staging using upsert logic.

### Incremental extraction

The following tables use incremental extraction:

- `customers`
- `addresses`
- `orders`
- `order_items`
- `payments`

The pipeline uses `updated_at` to identify new and changed records.

A 30-day lookback window is applied to help capture updates that may have been missed by an earlier run.

The pipeline also captures a fixed extraction cutoff at the beginning of each run. Records with `updated_at` values later than this cutoff are excluded from that extraction.

### Watermark management

The last successful extraction timestamp is stored in `staging.etl_watermarks`.

The pipeline follows this process:

1. Read the saved watermark for each incremental table.
2. Calculate the lower extraction boundary using the 30-day lookback.
3. Extract records between the lower boundary and the fixed extraction cutoff.
4. Load all seven source tables into staging.
5. Advance the five incremental watermarks only after all table loads succeed.

If any table load fails, the watermark update is not performed. The next run can therefore reprocess the affected time range.

### Upsert logic

Records are loaded into staging using primary-key upsert logic.

This allows existing records to be updated without inserting duplicate primary keys.

The `order_items` table is processed in chunks of 1,000 records to manage larger data transfers.

## 5. Reliability and Logging

The ingestion process includes:

- SQLAlchemy database engines for pandas extraction and warehouse loading.
- Database connection handling.
- Retry attempts with increasing waiting periods for extraction failures.
- Exclusion of records with future `updated_at` timestamps relative to the extraction cutoff.
- Transactional loading of individual staging tables.
- Watermark updates after successful completion of all table loads.
- Logging of ingestion activity and errors.
- Run history stored in `staging.etl_runs`.

Warehouse loading errors are logged and cause the pipeline run to fail. They are not automatically retried by the current loading implementation. A subsequent run can reprocess records because the watermark is not advanced after an unsuccessful load.

The source database is only queried. All write operations take place in the local warehouse.

## 6. dbt Transformation

After ingestion, dbt transforms the raw staging tables.

The transformation process includes:

- Standardising text values.
- Trimming unnecessary spaces.
- Converting empty strings to NULL where appropriate.
- Standardising status values.
- Creating customer and product snapshots to preserve historical changes.
- Building dimension and fact tables in the `analytics` schema.
- Running data quality tests.

## 7. Analytics Output

The final warehouse star schema contains:

- `analytics.dim_customer`
- `analytics.dim_product`
- `analytics.dim_date`
- `analytics.fact_order_items`

The fact table has a grain of one row per product line within a customer order.

The dimension tables provide customer, product, and date context for analytical queries.

## 8. Business Analysis

The analytics tables support five business questions:

1. How is monthly revenue changing compared with the previous month?
2. Which five products generate the highest revenue within each category?
3. What is each customer's lifetime value, and how can customers be segmented into value tiers?
4. Which payment methods have the highest and lowest success rates?
5. How many customers are new versus returning each month?

The SQL queries are stored in `sql/analysis_queries.sql`.

The results and interpretations are documented in `docs/business_insights.md`.

## 9. Conclusion

The pipeline separates transactional data from analytical workloads.

Python manages extraction, loading, incremental processing, and watermark tracking. dbt manages data cleaning, historical tracking, and analytical transformations.

The resulting analytics schema provides a structured star schema for business reporting and decision-making.