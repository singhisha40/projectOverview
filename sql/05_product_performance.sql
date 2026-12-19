SELECT
    product,
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 0) AS revenue,
    ROUND(SUM(profit), 0) AS profit,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct,
    RANK() OVER (ORDER BY SUM(profit) DESC) AS profit_rank
FROM sales
GROUP BY product, category
ORDER BY revenue DESC;
