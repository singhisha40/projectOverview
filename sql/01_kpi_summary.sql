SELECT
    COUNT(*) AS orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 0) AS total_revenue,
    ROUND(SUM(profit), 0) AS total_profit,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct,
    ROUND(AVG(revenue), 0) AS avg_order_value
FROM sales;
