Data Quality and Cleaning Rules



&#x20;1. Overview



Data quality checks and cleaning transformations are applied during the ELT pipeline to improve consistency, reliability, and analytical accuracy.



The source data is extracted from the Supabase PostgreSQL `shop` schema and loaded into the local warehouse staging schema.



dbt then transforms the raw staging data into clean analytical models.



&#x20;2. Data Cleaning Rules



The following cleaning rules are applied in the dbt staging layer:



\- Remove leading and trailing whitespace from text fields using `TRIM`.

\- Convert empty strings into NULL values using `NULLIF`.

\- Standardise text values where appropriate.

\- Convert order status variations such as `COMPLETE` and `Completed` into `completed`.

\- Apply consistent data types to fields used in analytical calculations.

\- Handle nullable values carefully in calculations to avoid incorrect results.



&#x20;3. Incremental Loading Quality



The ingestion pipeline uses `updated\_at` to identify new and changed records.



\- Categories and products use full loading.

\- Customers, addresses, orders, order items, and payments use incremental loading.

\- A 30-day lookback window helps capture recently changed records.

\- Future timestamps are excluded from incremental extraction.

\- Upserts prevent duplicate records during repeated loads.

\- Large order-item extractions are processed in chunks.



&#x20;4. dbt Data Tests



The dbt project includes tests to check:



\- Primary keys are unique and not null.

\- Required foreign keys are not null.

\- Fact-table foreign keys reference valid dimension records.

\- Order statuses contain accepted values.

\- Date dimension keys and dates are unique.



&#x20;5. Historical Data Tracking



Customer and product snapshots use Slowly Changing Dimension Type 2 (SCD Type 2). This preserves historical versions when tracked customer or product attributes change.



&#x20;6. Source-to-Warehouse Validation



The fact table was reconciled against the source data.



| Metric			 | Source 	 | Warehouse 	 |

| Order line items		 | 3,651 	 | 3,651 	 |

| Distinct orders		 | 1,485 	 | 1,485 	 |

| Units sold 			 | 7,318 	 | 7,318 	 |

| Revenue 			 | 72,541,325.00 | 72,541,325.00 |



All four aggregate metrics matched.



&#x20;7. Conclusion



These data quality and validation practices help ensure that the analytical warehouse is consistent, reliable, and suitable for business reporting.

