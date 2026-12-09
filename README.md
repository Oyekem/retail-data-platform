

\## Warehouse Data Model



The warehouse uses a star schema with one fact table and three dimension tables.



\- `fact\_order\_items`: Sales transaction records.

\- `dim\_customer`: Customer information and historical changes.

\- `dim\_product`: Product and category information.

\- `dim\_date`: Calendar attributes for time-based analysis.



\### Warehouse ERD



See \[docs/warehouse\_erd.md](docs/warehouse\_erd.md) for the full warehouse ERD.



```mermaid

erDiagram

&#x20;   DIM\_CUSTOMER ||--o{ FACT\_ORDER\_ITEMS : places

&#x20;   DIM\_PRODUCT ||--o{ FACT\_ORDER\_ITEMS : sold\_as

&#x20;   DIM\_DATE ||--o{ FACT\_ORDER\_ITEMS : ordered\_on

```



\### Fact Table Grain



One row in `fact\_order\_items` represents one product line within one customer order.



\### Design Decision



Customer and product dimensions use Slowly Changing Dimension Type 2 (SCD Type 2). This preserves historical customer and product information when attributes change.



