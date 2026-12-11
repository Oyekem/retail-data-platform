\# Business Insights – Retail Data Platform



\## Introduction



This document presents the findings from five business questions analysed using the retail data warehouse. The analysis uses data transformed into a star schema with dbt, including customer, product, date, and order-item fact tables.



The purpose is to identify revenue trends, top-performing products, customer value, payment performance, and customer purchasing patterns.







\## 1. Monthly Revenue Trends



\*\*Business question:\*\* How is monthly revenue changing compared with the previous month?



\*\*SQL techniques:\*\* Common Table Expressions (CTEs), aggregation, and the `LAG()` window function.



\### Key findings

\- October 2026 recorded the highest monthly completed revenue of \*\*₦7,491,610\*\*, from 139 completed orders.

\- Revenue increased consistently from June through October.

\- November revenue decreased to \*\*₦4,982,180\*\*, representing a \*\*33.50% decrease\*\* compared with October.

\- February recorded a significant increase of \*\*697.57%\*\* compared with January. This percentage was influenced by January's relatively low revenue of ₦285,475.

\- December recorded ₦169,615 from five completed orders. December's figures represent a partial month because the analysis was conducted before the month ended.



\### Interpretation

The business experienced strong revenue growth between June and October, suggesting improved sales performance during that period. However, the decline in November may require further investigation.



December should not be compared directly with completed months because its figures cover only part of the month.



\### Recommendation

Investigate the factors behind the November revenue decline, including product availability, customer demand, promotions, and order cancellations. Continue monitoring monthly revenue to identify whether the decline is temporary or part of a longer-term trend.









\## 2. Top Five Products by Revenue Within Each Category



\*\*Business question:\*\* Which five products generate the highest revenue in each product category?



\*\*SQL techniques:\*\* Joins, aggregation, and the `ROW\_NUMBER()` window function.



\### Key findings

The analysis identified the top five revenue-generating products within each of the eight product categories.



The highest-revenue product in each category was:

| Product Category | Top Product | Revenue |

|---|---|---:|

| Beauty \& Personal Care | Perfume Spray | ₦1,379,675 |

| Books \& Stationery | Paperback Novel | ₦431,000 |

| Electronics | Smart Watch | ₦3,290,000 |

| Fashion | Canvas Sneakers | ₦1,851,150 |

| Groceries | Tomato Paste Carton | ₦1,050,600 |

| Home \& Kitchen | Blender | ₦2,653,000 |

| Sports \& Outdoors | Dumbbell Set | ₦1,907,100 |

| Toys \& Games | Remote Control Car | ₦1,527,000 |



\### Interpretation

Smart Watch generated the highest revenue among the category-leading products, followed by Blender and Dumbbell Set.



The results show that revenue performance differs across product categories. Identifying leading products helps the business understand which items contribute most to sales.



\### Recommendation

Prioritise stock availability for high-revenue products and investigate opportunities to promote other products within their categories. The business should also monitor the performance of lower-ranked products to identify items that may benefit from promotions or improved visibility.









\## 3. Customer Lifetime Value and Customer Segmentation



\*\*Business question:\*\* How much revenue does each customer generate, and how can customers be grouped according to their lifetime value?



\*\*SQL techniques:\*\* Aggregation, joins, `CASE` expressions, and the `NTILE()` window function.



\### Key findings

The analysis calculated customer lifetime value (CLV) using revenue from completed orders.



The highest-value customers included:

| Customer | Customer ID | Lifetime Value | Tier |

|---|---:|---:|---|

| Halima Salami | 116 | ₦622,750 | Gold |

| Segun Adeyemi | 49 | ₦525,765 | Gold |

| Ngozi Musa | 198 | ₦440,095 | Gold |



Customers were divided into three groups:

\- \*\*Gold:\*\* Customers in the highest third of lifetime revenue.

\- \*\*Silver:\*\* Customers in the middle third.

\- \*\*Bronze:\*\* Customers in the lowest third.



Some customers recorded zero lifetime value because they had no completed purchases during the analysed period.



\### Interpretation

The results show that a relatively small group of customers generates high completed-order revenue. Customer segmentation makes it easier to identify valuable customers and understand differences in purchasing behaviour.



The `NTILE(3)` function creates relative groups based on the customers included in the analysis. Therefore, Gold, Silver, and Bronze are relative rankings rather than fixed spending thresholds.



\### Recommendation

Develop customer retention strategies for Gold customers, including loyalty rewards and personalised promotions. Encourage Silver and Bronze customers to make repeat purchases through relevant offers and improved customer engagement.











\## 4. Payment Success Rate by Payment Method



\*\*Business question:\*\* Which payment methods have the highest and lowest payment success rates?



\*\*SQL techniques:\*\* Aggregation, conditional counting, and percentage calculations.



\### Key findings

The analysis evaluated 1,583 payment attempts across five payment methods.



| Payment Method | Attempts | Successful Payments | Success Rate |

|---|---:|---:|---:|

| Pay on Delivery | 313 | 249 | 79.55% |

| Bank Transfer | 349 | 277 | 79.37% |

| Wallet | 307 | 233 | 75.90% |

| USSD | 327 | 247 | 75.54% |

| Card | 287 | 216 | 75.26% |



\- Pay on Delivery recorded the highest success rate at \*\*79.55%\*\*.

\- Bank Transfer followed closely at \*\*79.37%\*\*.

\- Card payments recorded the lowest success rate at \*\*75.26%\*\*.

\- The overall payment success rate was approximately \*\*77.19%\*\*.



\### Interpretation

Payment success rates vary across payment methods. Although the differences are not extremely large, card and USSD payments have lower success rates than Pay on Delivery and Bank Transfer.



Failed payments may affect the customer experience and potentially result in lost sales.



\### Recommendation

Investigate failed card and USSD transactions to identify possible technical or processing issues. Monitor payment performance regularly and ensure that customers have reliable alternative payment options.













\## 5. New vs Returning Customers



\*\*Business question:\*\* How many customers are making their first completed purchase compared with customers who have purchased before?



\*\*SQL techniques:\*\* CTEs, date aggregation, joins, and conditional aggregation.



\### Key findings

The analysis classified customers according to their first completed purchase month.



\- January recorded six new customers and no returning customers.

\- February recorded 42 new customers and one returning customer.

\- Returning customer activity increased during the following months.

\- October recorded 72 returning customers and 19 new customers.

\- November recorded 58 returning customers and 19 new customers.

\- December recorded five returning customers and no new customers. December represents a partial month.



\### Interpretation

The results indicate that returning customer activity increased as the year progressed. By October, returning customers accounted for most of the customers making completed purchases.



This suggests that customer retention and repeat purchasing became increasingly important contributors to monthly sales activity.



For this analysis, a new customer is one whose first completed purchase occurred in the month being analysed. A returning customer is one who had made a completed purchase in an earlier month and purchased again.



\### Recommendation

Continue investing in customer retention through loyalty programmes, personalised offers, and consistent customer engagement. The business should also maintain customer acquisition activities to attract new buyers and build its future customer base.













\## Overall Business Recommendations



Based on the five analyses, the following actions are recommended:



1\. \*\*Monitor revenue trends:\*\* Investigate monthly revenue declines and identify factors behind periods of strong growth.

2\. \*\*Prioritise high-performing products:\*\* Maintain adequate inventory for products that generate the most revenue in their categories.

3\. \*\*Improve customer retention:\*\* Reward high-value customers and encourage repeat purchases across all customer segments.

4\. \*\*Improve payment reliability:\*\* Investigate payment failures, particularly for card and USSD transactions.

5\. \*\*Balance acquisition and retention:\*\* Continue attracting new customers while encouraging existing customers to purchase repeatedly.

