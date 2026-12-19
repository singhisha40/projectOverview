SELECT
    region,
    COUNT(*) AS orders,
    ROUND(SUM(revenue), 0) AS revenue,
    ROUND(SUM(profit), 0) AS profit,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct,
    ROUND(100.0 * AVG(discount), 2) AS avg_discount_pct
FROM sales
GROUP BY region
ORDER BY revenue DESC;
