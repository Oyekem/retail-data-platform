\# Business Analysis and Insights



\## 1. Monthly Sales Revenue and Order Metrics



What the results tell us:

\- October recorded the highest revenue: 10,505,940.

\- December recorded the lowest revenue: 187,115, but the data only contains six orders for that month.

\- October also had the highest order count: 204.

\- September had the highest completed revenue: 6,369,035.

\- Overall, total revenue exceeds completed revenue because the first measure includes every order status.



Sales revenue increased substantially from January through October 2026, reaching its highest point in October at 10,505,940. Revenue declined in November, while December's figures are much lower and may reflect an incomplete reporting period.





October was the strongest month by total revenue and order volume, while September led in completed sales revenue.











\## 2. Top-Performing Products



Highest revenue product identified

Smart Watch is the highest-revenue product.

\- Revenue: 4,922,750

\- Units sold: 148

\- Number of orders: 72

The next two products are Blender (4,116,000) and Dinner Set (3,605,800).



Smart Watch is the leading product by sales revenue, generating 4,922,750 from 148 units across 72 orders. Electronics and Home \& Kitchen products feature prominently among the top-performing products.

















\## 3. Product Category Performance



Home \& Kitchen generated the highest category revenue at 14,468,250.00, followed by Electronics at 13,647,700.00.



Beauty \& Personal Care recorded the highest unit sales at 982 units, despite ranking fifth in revenue.



Higher sales volume does not necessarily translate into higher revenue. Home \& Kitchen leads by revenue, while Beauty \& Personal Care leads by units sold.













\## 4. Customer Purchasing Behaviour



Your highest-value customer is Halima Salami (customer 116).

\- Orders: 11

\- Units purchased: 58

\- Revenue: 760,575

\- Average order value: 69,143.18



Customer 20, Obinna Ogunleye, recorded the highest average order value in the top 20 at 95,290.00, despite placing only five orders.



The results also show that some customers have fewer orders but higher average order values. For example, customer 20 has five orders and an average order value of 95,290.



Customer 116 generates the highest total revenue among the 20 customers returned, while customer 20 has the highest average order value in this group. Customer value should therefore be assessed using both purchasing frequency and average order value.











\## 5. Payment and Order Status Analysis

After using the cleaned dbt staging models, inconsistent order statuses were standardised into six groups: cancelled, completed, pending, processing, refunded, and shipped.



Key findings:

\- Completed orders: Successful payments appear across all five payment methods. Bank transfer records the highest successful payment amount at 10,362,025.00.

\- Failed payments: There are also 78 failed payment records associated with completed orders.

\- Pending orders: All 85 payment records have pending payment statuses.

\- Refunded orders: All 59 payment records have refunded payment statuses.

\- Cancelled orders: All 118 payment records have failed payment statuses.



Payment and order statuses reveal useful operational patterns. The presence of failed payments on completed orders also highlights the importance of analysing payment status separately from order status. Standardising inconsistent order status text improves reporting accuracy.











\## 6. Source-to-Warehouse Validation



The warehouse fact table was compared against the source order and order-item data.



| Metric 		| Source 	| Warehouse |

| Order line items 	| 3,651 	| 3,651 |

| Distinct orders 	| 1,485 	| 1,485 |

| Units sold 		| 7,318 	| 7,318 |

| Revenue 		| 72,541,325.00 | 72,541,325.00 |



All four aggregate metrics matched exactly.



The warehouse fact table reconciles with the source for the tested row counts, order counts, units, and revenue totals.

