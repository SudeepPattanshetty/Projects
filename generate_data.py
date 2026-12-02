
import pandas as pd
import numpy as np

# Make results reproducible
np.random.seed(42)

# Number of sales transactions
n = 1000

# Generate data
data = {
    "Order_ID": [f"ORD-{i:04d}" for i in range(1, n + 1)],

    "Order_Date": pd.date_range(
        start="2025-01-01",
        periods=n,
        freq="D"
    ),

    "Region": np.random.choice(
        ["North", "South", "East", "West"],
        n
    ),

    "Category": np.random.choice(
        ["Electronics", "Furniture", "Clothing", "Books"],
        n
    ),

    "Product": np.random.choice(
        ["Laptop", "Chair", "T-Shirt", "Book",
         "Phone", "Table", "Shoes", "Headphones"],
        n
    ),

    "Quantity": np.random.randint(1, 10, n),

    "Unit_Price": np.random.randint(100, 5000, n),

    "Discount": np.random.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        n
    )
}

df = pd.DataFrame(data)

# Calculate sales after discount
df["Sales"] = (
    df["Quantity"]
    * df["Unit_Price"]
    * (1 - df["Discount"])
)

# Simulate cost as 70% of sales
df["Cost"] = df["Sales"] * 0.70

# Calculate profit
df["Profit"] = df["Sales"] - df["Cost"]

# Save dataset
df.to_csv("data/sales_data.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Total records:", len(df))