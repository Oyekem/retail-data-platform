

\# Retail Data Warehouse ERD



\## Star Schema



```mermaid

erDiagram

&#x20;   DIM\_CUSTOMER ||--o{ FACT\_ORDER\_ITEMS : places

&#x20;   DIM\_PRODUCT ||--o{ FACT\_ORDER\_ITEMS : sold\_as

&#x20;   DIM\_DATE ||--o{ FACT\_ORDER\_ITEMS : ordered\_on



&#x20;   DIM\_CUSTOMER {

&#x20;       bigint customer\_key PK

&#x20;       bigint customer\_id

&#x20;       text first\_name

&#x20;       text last\_name

&#x20;       text email

&#x20;       text city

&#x20;       text country

&#x20;       timestamptz effective\_from

&#x20;       timestamptz effective\_to

&#x20;       boolean is\_current

&#x20;   }



&#x20;   DIM\_PRODUCT {

&#x20;       bigint product\_key PK

&#x20;       bigint product\_id

&#x20;       text sku

&#x20;       text product\_name

&#x20;       text category\_name

&#x20;       numeric unit\_price

&#x20;       numeric cost\_price

&#x20;       timestamptz effective\_from

&#x20;       timestamptz effective\_to

&#x20;       boolean is\_current

&#x20;   }



&#x20;   DIM\_DATE {

&#x20;       int date\_key PK

&#x20;       date full\_date

&#x20;       int day\_number

&#x20;       int month\_number

&#x20;       int quarter\_number

&#x20;       int year\_number

&#x20;   }



&#x20;   FACT\_ORDER\_ITEMS {

&#x20;       bigint order\_item\_id PK

&#x20;       bigint order\_id

&#x20;       bigint customer\_key FK

&#x20;       bigint product\_key FK

&#x20;       int order\_date\_key FK

&#x20;       int quantity

&#x20;       numeric unit\_price

&#x20;       numeric discount\_pct

&#x20;       numeric sales\_amount

&#x20;       text order\_status

&#x20;   }

```



\## Fact Table Grain



One row in `fact\_order\_items` represents one product line within one customer order.



\## Design Decisions



1\. Surrogate keys are used for customer and product dimensions.

2\. Customer and product dimensions use Slowly Changing Dimension Type 2 to preserve historical changes.

3\. The date dimension provides calendar attributes for time-based analysis.

4\. The fact table stores quantities, prices, discounts and calculated sales amounts.

5\. Original source IDs are retained for traceability.



