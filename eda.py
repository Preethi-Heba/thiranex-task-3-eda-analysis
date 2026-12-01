
import pandas as pd

# Load dataset
df = pd.read_csv("data/supermarket_sales.csv")

# Display basic information
print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nDATASET INFORMATION")
df.info()

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())


# CATEGORICAL DATA ANALYSIS

categorical_columns = [
    "Branch",
    "City",
    "Customer type",
    "Gender",
    "Product line",
    "Payment"
]

for column in categorical_columns:
    print(f"\n--- {column} ---")
    print(df[column].value_counts())
    print("\nPercentage distribution:")
    print((df[column].value_counts(normalize=True) * 100).round(2))
# REVENUE ANALYSIS BY PRODUCT LINE

print("\nREVENUE BY PRODUCT LINE")

revenue_by_product = df.groupby("Product line")["Total"].sum().sort_values(ascending=False)

print(revenue_by_product.round(2))

# REVENUE ANALYSIS BY BRANCH

print("\nREVENUE BY BRANCH")

revenue_by_branch = df.groupby("Branch")["Total"].sum().sort_values(ascending=False)

print(revenue_by_branch.round(2))

# CUSTOMER RATING VS SPENDING

print("\nRATING VS SPENDING")

rating_spending_corr = df["Rating"].corr(df["Total"])

print("Correlation:", round(rating_spending_corr, 3))

# CORRELATION ANALYSIS

print("\nCORRELATION MATRIX")

numeric_df = df.select_dtypes(include="number")

correlation_matrix = numeric_df.corr()

print(correlation_matrix.round(2))

import matplotlib.pyplot as plt
import seaborn as sns

# VISUALIZATION 1: REVENUE BY PRODUCT LINE

plt.figure(figsize=(10, 6))

revenue_by_product.plot(kind="bar")

plt.title("Revenue by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("outputs/revenue_by_product.png")
plt.show()


# VISUALIZATION 2: REVENUE BY BRANCH

plt.figure(figsize=(8, 5))

revenue_by_branch.plot(kind="bar")

plt.title("Revenue by Branch")
plt.xlabel("Branch")
plt.ylabel("Total Revenue")
plt.tight_layout()

plt.savefig("outputs/revenue_by_branch.png")
plt.show()


# VISUALIZATION 3: CORRELATION HEATMAP

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.tight_layout()

plt.savefig("outputs/correlation_heatmap.png")
plt.show()
