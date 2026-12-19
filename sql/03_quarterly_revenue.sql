SELECT
    strftime('%Y', order_date) AS year,
    'Q' || ((CAST(strftime('%m', order_date) AS INTEGER) + 2) / 3) AS quarter,
    ROUND(SUM(revenue), 0) AS revenue,
    ROUND(SUM(profit), 0) AS profit,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct
FROM sales
GROUP BY year, quarter
ORDER BY year, quarter;
