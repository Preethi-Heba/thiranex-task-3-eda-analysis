# Task 3: Exploratory Data Analysis (EDA)

## Project Overview
This project focuses on performing Exploratory Data Analysis (EDA) on a Supermarket Sales dataset to identify patterns, trends, and relationships in sales data.

## Dataset
- **Dataset:** Supermarket Sales
- **Records:** 1,000 rows
- **Features:** 17 columns
- **Data Quality:** No missing values or duplicate records.

## Objectives
- Understand the dataset using statistical summaries.
- Analyze categorical and numerical variables.
- Identify revenue patterns across product lines and branches.
- Examine relationships between numerical variables.
- Visualize important findings using charts.

## Key Findings
- Food and Beverages generated the highest revenue among product lines.
- Branch C recorded the highest total revenue.
- E-wallet was the most frequently used payment method.
- Quantity and gross income showed a positive correlation (0.71).
- Customer ratings had almost no linear correlation with total spending (-0.036).

## Visualizations
The project includes:
- Revenue by Product Line
- Revenue by Branch
- Correlation Heatmap

All visualizations are available in the `outputs/` folder.

## Project Structure
```text
Task 3/
├── data/
│   └── supermarket_sales.csv
├── outputs/
│   ├── correlation_heatmap.png
│   ├── revenue_by_branch.png
│   └── revenue_by_product.png
├── eda.py
├── eda_report.md
├── README.md
└── .gitignore
```

## Tools and Libraries
- Python
- Pandas
- Matplotlib
- Seaborn

## How to Run
1. Clone or download this repository.
2. Install the required libraries:
   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Run the analysis:
   ```bash
   python3 eda.py
   ```

## Detailed Report
Refer to `eda_report.md` for the complete analysis, statistical summaries, and conclusions.