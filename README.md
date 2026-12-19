# Sales and Revenue Performance Analysis

An analysis of two years of sales data to find out where the money comes from, what is underperforming and what could be done about it.

The dataset is synthetic. I generated it with a Python script, so the findings show the method and are not about a real company.

## Tools

* **Python** (pandas, matplotlib) to create and explore the data
* **SQL** (SQLite) for extraction and aggregation
* **Excel** for financial calculations and pivot tables
* **Power BI** for the dashboard

## Dataset

12,000 orders from January 2024 to December 2025, covering 4 regions, 4 categories and 12 products. Amounts are in INR.

|Column|Meaning|
|-|-|
|order\_id, order\_date|Order reference and date|
|region|North, South, East or West|
|product, category|What was sold|
|quantity, unit\_price, unit\_cost|Units and price and cost per unit|
|discount|Discount given, 0 to 15%|
|revenue|quantity x unit\_price x (1 - discount)|
|cost|quantity x unit\_cost|
|profit|revenue - cost|

## Dashboard

![Overview](images/dashboard_overview.png)

---

![Regions](images/dashboard_regions.png)

---

![Products](images/dashboard_products.png)

---

Headline numbers
---

|KPI|Value|
|-|-|
|Total revenue|INR 183.97M|
|Total profit|INR 28.12M|
|Profit margin|15.3%|
|Average order value|INR 15,331|
|Revenue growth, 2025 vs 2024|10.9%|


## What I found

* **Sales are seasonal.** October to December brings in 32.5% of revenue, and the peak shows up in both years.
* **Laptops sell a lot but earn little.** They are 34% of revenue but only 14% of profit, at a 6.2% margin.
* **Smartphones make the most profit**, about INR 5.98M.
* **Accessories punch above their weight.** They are under 8% of revenue but about 21% of profit.
* **East is the weakest region.** It has the lowest revenue and margin (14.1%) and the highest average discount (6.1% against about 4.3% elsewhere).
* **Deep discounts hurt.** At 15% off, laptops and printers are sold at a loss.
* **Notebook packs, desk lamps and bookshelves** contribute the least revenue.


## Recommendations

1. **Cap discounts on laptops and printers at 5%.** On past orders this would have added up to INR 1.42M in profit, about 5% more, if no sales were lost. Test it in one region first, because some buyers may walk away.
2. **Tighten discount approval in East** and bring it in line with the other regions.
3. **Bundle accessories with laptops and phones**, such as a mouse or headphones, to lift the margin on each order.
4. **Plan stock and marketing for the festive quarter** by September.
5. **Use February for clearance or bundle offers** on slow furniture and office items, without selling below cost.
6. **Review the slow products.** Keep the high margin ones as add-ons and look at pricing or supplier cost for bookshelves.

## Folder structure

```
data/        sales\_data.csv and sales.db
scripts/     data generation and database loading
sql/         six queries, one per question
notebooks/   exploratory analysis
excel/       workbook with formulas, pivot tables and a discount what-if
powerbi/     DAX measures and dashboard build guide
images/      charts
```

## How to run

```
pip install -r requirements.txt
python scripts/generate\_data.py
python scripts/load\_database.py
```

Then run any query in `sql/` against `data/sales.db`, or open the notebook:

```
jupyter notebook notebooks/sales\_analysis.ipynb
```

## Limitations

* The data is generated, so the patterns were built into it.
* Costs are fixed per product and there are no returns, shipping or tax.
* Two years is a short period for judging seasonality.

