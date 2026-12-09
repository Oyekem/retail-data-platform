CREATE SCHEMA IF NOT EXISTS analytics;



-- =========================================
-- RETAIL DATA WAREHOUSE: STAR SCHEMA
-- =========================================

CREATE SCHEMA IF NOT EXISTS analytics;

-- 1. CUSTOMER DIMENSION
CREATE TABLE IF NOT EXISTS analytics.dim_customer (
    customer_key BIGSERIAL PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    signup_date DATE,
    is_active BOOLEAN,
    city TEXT,
    state TEXT,
    country TEXT,
    effective_from TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    effective_to TIMESTAMPTZ,
    is_current BOOLEAN NOT NULL DEFAULT TRUE
);

-- 2. PRODUCT DIMENSION
CREATE TABLE IF NOT EXISTS analytics.dim_product (
    product_key BIGSERIAL PRIMARY KEY,
    product_id BIGINT NOT NULL,
    sku TEXT,
    product_name TEXT,
    category_name TEXT,
    unit_price NUMERIC(12,2),
    cost_price NUMERIC(12,2),
    is_active BOOLEAN,
    effective_from TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    effective_to TIMESTAMPTZ,
    is_current BOOLEAN NOT NULL DEFAULT TRUE
);

-- 3. DATE DIMENSION
CREATE TABLE IF NOT EXISTS analytics.dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    day_number INTEGER,
    month_number INTEGER,
    month_name TEXT,
    quarter_number INTEGER,
    year_number INTEGER,
    day_of_week TEXT,
    is_weekend BOOLEAN
);

-- 4. ORDER ITEMS FACT TABLE
CREATE TABLE IF NOT EXISTS analytics.fact_order_items (
    order_item_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    customer_key BIGINT REFERENCES analytics.dim_customer(customer_key),
    product_key BIGINT REFERENCES analytics.dim_product(product_key),
    order_date_key INTEGER REFERENCES analytics.dim_date(date_key),
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    discount_pct NUMERIC(5,2),
    sales_amount NUMERIC(14,2),
    order_status TEXT
);
