CREATE VIEW retail_kpi_summary AS

SELECT
store_id,
SUM(amount) total_sales,
COUNT(transaction_id) transactions
FROM gold.retail_metrics
GROUP BY store_id;