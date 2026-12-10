Warehouse Data Model
The data warehouse uses a star schema consisting of one fact table and three dimension tables.


Dimension Tables
dim_customer: Stores customer information and historical changes.
dim_product: Stores product and category information.
dim_date: Stores calendar attributes for time-based analysis.


Fact Table
fact_order_items: Stores sales transaction records at order-item level.


Warehouse ERD
See docs/warehouse_erd.md for the full warehouse ERD.


erDiagram
    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : places
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : sold_as
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : ordered_on


Fact Table Grain
One row in fact_order_items represents one product line within one customer order.


Design Decision
Customer and product dimensions use Slowly Changing Dimension Type 2 (SCD Type 2). This preserves historical customer and product information when attributes change.


Data Ingestion
1. Python scripts extract data from the Supabase PostgreSQL source database and load it into the local PostgreSQL data warehouse.
2. Source tables are read from the shop schema.
3. Extracted data is loaded into the warehouse staging schema.
4. Full loading is used for categories and products.
5. Incremental loading using updated_at is used for customers, addresses, orders, order items, and payments.
6. Credentials are stored in .env and excluded from Git.


Data Transformation with dbt
dbt transforms the raw staging tables into clean analytical models.

The transformation process includes:
1.Staging models for all seven source tables.
2. Data cleaning and standardisation.
3. Customer and product snapshots for historical tracking.
4. Three dimension models and one fact model.
5. Data quality tests and relationship checks.

The final analytical models are stored in the warehouse analytics schema.


Business Analysis
Five SQL business questions were developed in sql/analysis_queries.sql:

1. Monthly sales revenue and order metrics.
2. Top-performing products.
3. Product category performance.
4. Customer purchasing behaviour.
5. Payment and order status analysis.

Business findings are documented in docs/business_insights.md.

Data Validation
The analytical fact table was reconciled against the source data.


All four aggregate metrics matched.