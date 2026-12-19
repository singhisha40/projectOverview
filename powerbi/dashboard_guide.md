# Building the Power BI dashboard

## Load the data

1. Open Power BI Desktop, choose **Get data > Text/CSV** and pick `data/sales_data.csv`.
2. Check that `order_date` is a Date column and the money columns are numbers, then load.
3. Go to **Modeling > New table** and paste the `Calendar` block from `measures.dax`.
4. Right click the Calendar table and mark it as a date table using `Date`.
5. In Model view, drag `Calendar[Date]` onto `sales_data[order_date]`.
6. Select `Calendar[Month]` and set **Sort by column** to `Month No`.
7. Add the other measures one at a time with **New measure**.
8. Format Profit Margin, Average Discount and both growth measures as percentages.

## Page 1: Overview

| Visual | Fields |
|---|---|
| Cards | Total Revenue, Total Profit, Profit Margin, Total Orders |
| Line chart | Axis: Calendar Year and Month, Values: Total Revenue |
| Clustered column | Axis: Quarter, Legend: Year, Values: Total Revenue |
| Slicers | Year, region, category |

Add Monthly Growth to the line chart tooltip.

## Page 2: Regions

| Visual | Fields |
|---|---|
| Bar chart | Axis: region, Values: Total Revenue |
| Table | region, Total Revenue, Total Profit, Profit Margin, Average Discount |
| Matrix | Rows: region, Columns: category, Values: Profit Margin |

## Page 3: Products

| Visual | Fields |
|---|---|
| Bar chart | Axis: product, Values: Total Profit |
| Scatter | Values: product, X: Total Revenue, Y: Profit Margin |
| Table | product, Units Sold, Total Revenue, Profit Margin |
| Column chart | Axis: discount, Values: Profit Margin |

For the discount column chart, set the `discount` column to **Don't summarize**.

## Check your numbers

With no filters selected you should see about 183.97M revenue, 28.12M profit, a 15.3% margin and 12,000 orders.

## Finish

Save the file as `powerbi/sales_dashboard.pbix`, take a screenshot of each page, save them in `images/` and add them to the main README.
