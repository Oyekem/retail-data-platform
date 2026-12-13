Warehouse Data Model
The data warehouse uses a star schema consisting of one fact table and three dimension tables.

--
Dimension Tables
dim_customer, dim_Product and dim_date

--
Fact Table
fact_order_items

Warehouse ERD - The full ERD is in docs/warehouse_erd.md

--
erDiagram
    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : places
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : sold_as
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : ordered_on
--
Fact Table Grain: One row in fact_order_items represents one product line within one customer order.

Design Decision
Customer and product dimensions use Slowly Changing Dimension Type 2 (SCD Type 2). This preserves historical customer and product information when attributes change.

--
Data Ingestion
1. Python scripts was used to extract data from the Supabase PostgreSQL source database and then it was loaded to the local PostgreSQL data warehouse.
2. The source tables are read from the shop schema.
3. The extracted data is loaded into the warehouse staging schema.
4. Incremental loading using updated_at is used for customers, addresses, orders, order items, and payments while full loading is used for categories and products.
5. Credentials are stored in .env and not included Git while env.example was.

--
Data Transformation with dbt
dbt transforms the raw staging tables into clean analytical models.

The transformation process includes:
1. Staging models for all seven source tables.
2. Data cleaning and standardisation.
3. Customer and product snapshots for historical tracking.
4. Three dimension models and one fact model.
5. Data quality tests and relationship checks.

The final analytical models are stored in the warehouse analytics schema.

--
Business Analysis
Five SQL business questions were developed in sql/analysis_queries.sql:
1. What is the monthly revenue, and how does it compare with the previous month? (CTE + LAG)
2. What are the top 5 products by revenue within each category? (window function ranking)
3. What is each customer's lifetime value, and which tier (Gold, Silver, Bronze) are they in? (CASE or NTILE)
4. What is the payment success rate by payment method?
5. How many customers are new versus returning each month?

Business findings are documented in docs/business_insights.md.

Data Validation
The analytical fact table was reconciled against the source data and all four aggregate metrics matched.
