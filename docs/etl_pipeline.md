ETL Pipeline Documentation



&#x20;1. Overview



This project uses an ELT architecture to move data from a transactional PostgreSQL database into a separate data warehouse.



Python handles data extraction and loading, while dbt handles transformations. The source database is read-only; all data is loaded and transformed in the local warehouse.



&#x20;2. Pipeline Architecture



The pipeline follows these stages:



1\. \*Source:\* Supabase PostgreSQL database, using the `shop` schema.

2\. \*Extract:\* Python connects to the source and reads the required tables.

3\. \*Load:\* Extracted data is loaded into the local PostgreSQL warehouse under the `staging` schema.

4\. \*Transform:\* dbt cleans and standardizes staging data, then builds dimensions and fact tables.

5\. \*Analyse:\* SQL queries use the analytics star schema to answer business questions.



&#x20;3. Source Tables



The pipeline extracts seven source tables:



\- `categories`

\- `customers`

\- `addresses`

\- `products`

\- `orders`

\- `order\_items`

\- `payments`



&#x20;4. Full and Incremental Loading



Full loading

The following tables use full loading:

\- `categories`

\- `products`



Their staging data is refreshed from the source during ingestion.



Incremental loading

The following tables use incremental loading:

\- `customers`

\- `addresses`

\- `orders`

\- `order\_items`

\- `payments`



The pipeline uses `updated\_at` to identify new and changed records. A 30-day lookback window is applied to help capture updates that may have been missed by an earlier run.



Records are loaded into staging using upsert logic so that existing records can be updated without creating duplicate primary keys.



The `order\_items` table is processed in chunks of 1,000 records to manage larger data transfers.



&#x20;5. Reliability and Logging



The ingestion process includes:

\- Connection handling for the source and warehouse databases.

\- Retry attempts when an extraction or loading operation fails.

\- Waiting periods between retry attempts.

\- Exclusion of records with future `updated\_at` timestamps.

\- Logging of ingestion activity and errors.

\- Run history stored in `staging.etl\_runs`.



The source database is only queried. All write operations take place in the local warehouse.



&#x20;6. dbt Transformation



After ingestion, dbt transforms the raw staging tables.



The transformation process includes:

\- Standardizing text values.

\- Trimming unnecessary spaces.

\- Converting empty strings to NULL where appropriate.

\- Standardizing status values.

\- Creating customer and product snapshots to preserve historical changes.

\- Building dimension and fact tables in the `analytics` schema.

\- Running data quality tests.



&#x20;7. Analytics Output



The final warehouse star schema contains:

\- `analytics.dim\_customer`

\- `analytics.dim\_product`

\- `analytics.dim\_date`

\- `analytics.fact\_order\_items`



The fact table has a grain of one row per product line within a customer order.



&#x20;8. Business Analysis



The analytics tables support five business questions covering:

1\. Monthly revenue and order performance.

2\. Top-performing products.

3\. Product category performance.

4\. Customer purchasing behaviour.

5\. Payment and order status patterns.



The analysis and findings are documented in `docs/business\_insights.md`.



&#x20;9. Conclusion



The pipeline separates transactional data from analytical workloads. Python manages extraction and loading, dbt manages data transformation, and the analytics schema provides a structured star schema for business reporting.

