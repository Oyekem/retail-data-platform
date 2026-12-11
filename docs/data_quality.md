# Data Quality and Cleaning Rules

## 1. Overview

Data quality checks and cleaning transformations are applied throughout the ELT pipeline to improve consistency, reliability, and analytical accuracy.

The source data is extracted from the Supabase PostgreSQL `shop` schema and loaded into the local warehouse staging schema.

The dbt transformation layer then cleans and standardises the staging data before building the analytical models.

## 2. Data Cleaning Rules

The following cleaning rules are applied in the dbt staging layer:

- Remove leading and trailing whitespace from text fields using `TRIM`.
- Convert empty strings into NULL values using `NULLIF`.
- Standardise text values where appropriate.
- Convert order status variations such as `COMPLETE` and `Completed` into `completed`.
- Apply consistent data types to fields used in analytical calculations.
- Handle nullable values carefully in calculations to avoid incorrect results.

These transformations improve consistency while preserving the original source data in the staging layer.

## 3. Incremental Loading Quality

The ingestion pipeline uses `updated_at` to identify new and changed records.

- Categories and products use full extraction.
- Customers, addresses, orders, order items, and payments use incremental extraction.
- A 30-day lookback window helps capture recently changed records.
- A fixed extraction cutoff excludes records with future `updated_at` timestamps.
- Upserts prevent duplicate primary keys during repeated loads.
- Large order-item extractions are processed in chunks of 1,000 records.
- Watermarks are advanced only after all seven tables have loaded successfully.
- If a load fails, the watermarks remain unchanged so that the next run can reprocess the extracted records.

The incremental loading process uses primary-key conflict handling to update existing records rather than insert duplicate records.

## 4. dbt Data Tests

The dbt project includes tests to check:

- Primary keys are unique and not null.
- Required foreign keys are not null.
- Fact-table foreign keys reference valid dimension records.
- Order statuses contain accepted values.
- Date dimension keys and dates are unique.

These tests help detect structural and referential data quality problems before analytical results are used.

## 5. Historical Data Tracking

Customer and product snapshots use Slowly Changing Dimension Type 2 (SCD Type 2).

This preserves historical versions when tracked customer or product attributes change.

The analytical dimensions retain surrogate keys and effective date information to distinguish historical versions from current records.

## 6. Source-to-Warehouse Validation

The fact table was reconciled against the source data using four aggregate metrics.

| Metric | Source | Warehouse |
|---|---:|---:|
| Order line items | 3,651 | 3,651 |
| Distinct orders | 1,485 | 1,485 |
| Units sold | 7,318 | 7,318 |
| Revenue | 72,541,325.00 | 72,541,325.00 |

All four aggregate metrics matched during the recorded validation.

These figures represent the previous reconciliation and should be checked again after the final ETL and dbt validation run.

## 7. Conclusion

The project applies data quality practices at both the ingestion and transformation stages.

Python manages extraction, incremental loading, upserts, and watermark tracking. dbt applies cleaning rules, historical tracking, dimensional modelling, and automated data tests.

Together, these practices help ensure that the analytical warehouse is consistent, reliable, and suitable for business reporting.