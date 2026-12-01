# Exploratory Data Analysis (EDA) – Supermarket Sales

## 1. Project Overview

This project performs Exploratory Data Analysis (EDA) on a supermarket sales dataset to identify patterns, trends, and relationships between different variables.

The analysis focuses on product revenue, branch performance, customer behaviour, payment preferences, and correlations between numerical variables.

## 2. Dataset Description

- **Dataset:** Supermarket Sales
- **Total records:** 1,000
- **Total columns:** 17
- **Numerical columns:** 8
- **Categorical columns:** 9

## 3. Data Quality Analysis

The dataset was examined for missing values, duplicate records, and data types.

- No missing values were found.
- No duplicate rows were found.
- All 17 columns contained 1,000 non-null records.

## 4. Statistical Analysis

Some important statistical observations:

- Average unit price: 55.67
- Average quantity per transaction: 5.51
- Average gross income: 15.38
- Average customer rating: 6.97

## 5. Categorical Data Analysis

- Branch A accounted for 34% of transactions.
- Members represented 50.1% of customers.
- Female customers represented 50.1% of transactions.
- Fashion accessories had the highest transaction count (17.8%).
- E-wallet was the most frequently used payment method (34.5%).

## 6. Revenue Analysis

### Revenue by Product Line

| Product Line | Revenue |
|---|---:|
| Food and beverages | 56,144.84 |
| Sports and travel | 55,122.83 |
| Electronic accessories | 54,337.53 |
| Fashion accessories | 54,305.90 |
| Home and lifestyle | 53,861.91 |
| Health and beauty | 49,193.74 |

Food and beverages generated the highest revenue, while health and beauty generated the lowest.

### Revenue by Branch

| Branch | Revenue |
|---|---:|
| C | 110,568.71 |
| A | 106,200.37 |
| B | 106,197.67 |

Branch C generated the highest revenue.

## 7. Customer Rating vs Spending

The correlation between customer rating and total spending was **-0.036**.

This indicates an extremely weak negative linear relationship. Customer spending does not show a meaningful linear association with customer ratings in this dataset.

## 8. Correlation Analysis

The correlation matrix revealed:

- Quantity and gross income: 0.71
- Unit price and gross income: 0.63
- Quantity and total: 0.71
- Rating and total: approximately -0.04

The gross margin percentage column returned NaN because it has a constant value.

Correlation indicates association and does not establish causation.

## 9. Visualizations

The following visualizations were generated:

1. Revenue by Product Line – `outputs/revenue_by_product.png`
2. Revenue by Branch – `outputs/revenue_by_branch.png`
3. Correlation Heatmap – `outputs/correlation_heatmap.png`

## 10. Conclusion

The analysis identified differences in revenue across product lines and branches. Food and beverages generated the highest product-line revenue, while Branch C recorded the highest branch revenue.

Customer ratings showed almost no linear relationship with spending. The correlation analysis also revealed positive relationships between quantity, unit price, and gross income.

Overall, this project helped identify useful patterns in supermarket sales data through statistical summaries, categorical analysis, correlation analysis, and visualizations.

## 11. Tools and Technologies

- Python
- Pandas
- Matplotlib
- Seaborn
- NumPy
- Jupyter/Terminal environment