SELECT
    ROUND(100 * discount, 0) AS discount_pct,
    COUNT(*) AS orders,
    ROUND(AVG(quantity), 2) AS avg_quantity,
    ROUND(SUM(revenue), 0) AS revenue,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct
FROM sales
GROUP BY discount
ORDER BY discount;
