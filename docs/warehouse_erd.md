# Retail Data Warehouse ERD

## Star Schema

The warehouse uses a star schema consisting of three dimension tables and one fact table.

The fact table records sales at product-line level, while the dimensions provide customer, product, and date context.

```mermaid
erDiagram

    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : places
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : sold_as
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : ordered_on

    DIM_CUSTOMER {
        bigint customer_key PK
        bigint customer_id
        text first_name
        text last_name
        text email
        text phone
        date signup_date
        boolean is_active
        timestamptz effective_from
        timestamptz effective_to
        boolean is_current
    }

    DIM_PRODUCT {
        bigint product_key PK
        bigint product_id
        text sku
        text product_name
        text category_name
        numeric unit_price
        numeric cost_price
        boolean is_active
        timestamptz effective_from
        timestamptz effective_to
        boolean is_current
    }

    DIM_DATE {
        int date_key PK
        date full_date
        int day_number
        int month_number
        text month_name
        int quarter_number
        int year_number
        text day_of_week
        boolean is_weekend
    }

    FACT_ORDER_ITEMS {
        bigint order_item_id PK
        bigint order_id
        bigint customer_key FK
        bigint product_key FK
        int order_date_key FK
        int quantity
        numeric unit_price
        numeric discount_pct
        numeric sales_amount
        text order_status
        timestamptz order_date
        timestamptz created_at
        timestamptz updated_at
    }
```

## Fact Table Grain

One row in `analytics.fact_order_items` represents one product line within one customer order.

For example, if an order contains three different products, the fact table contains three corresponding rows.

## Design Decisions

1. **Surrogate keys:** Customer and product dimensions use warehouse-generated surrogate keys to identify individual dimension versions.

2. **SCD Type 2:** Customer and product dimensions use Slowly Changing Dimension Type 2 snapshots to preserve historical changes to tracked attributes.

3. **Date dimension:** The date dimension provides calendar attributes such as month, quarter, year, day of week, and weekend indicators for time-based analysis.

4. **Fact table measures:** The fact table stores quantity, unit price, discount percentage, and calculated sales amount.

5. **Source traceability:** Original source identifiers, such as `customer_id`, `product_id`, `order_id`, and `order_item_id`, are retained for traceability.

6. **Sales calculation:** Sales amount is calculated from quantity, unit price, and discount percentage:

   `sales_amount = quantity * unit_price * (1 - discount_pct / 100)`

7. **Historical accuracy:** The customer and product surrogate keys allow fact records to reference the appropriate dimension versions.