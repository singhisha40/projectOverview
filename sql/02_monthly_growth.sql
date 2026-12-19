WITH monthly AS (
    SELECT
        strftime('%Y-%m', order_date) AS month,
        SUM(revenue) AS revenue,
        SUM(profit) AS profit
    FROM sales
    GROUP BY month
)
SELECT
    month,
    ROUND(revenue, 0) AS revenue,
    ROUND(profit, 0) AS profit,
    ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 2) AS mom_growth_pct
FROM monthly
ORDER BY month;
