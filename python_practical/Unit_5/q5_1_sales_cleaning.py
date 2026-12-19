# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 5 | Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd


def build_raw():
    data = {
        "Order_ID": range(1001, 1016),
        "Date": pd.date_range("2026-01-05", periods=15, freq="3D"),
        "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", np.nan, "East", "West", "North", "South", "East"],
        "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing",
                     "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                     "Clothing", "Grocery", "Electronics", "Clothing", np.nan],
        "Product": ["Phone", "Jacket", "Rice", "Laptop", "Shirt", "Oil", "Tablet", "Jeans",
                    "Tea", "Camera", "Saree", "Flour", "Headset", "Kurta", "Sugar"],
        "Units_Sold": [10, 25, 100, 5, np.nan, 60, 8, 30, 90, 4, 22, 75, np.nan, 28, 80],
        "Unit_Price": [15000, 2500, 60, 55000, 900, 150, 22000, np.nan, 250, 30000,
                       3500, 45, 2000, 1200, 50],
    }
    df = pd.DataFrame(data)
    # intentionally add 2 duplicate rows
    return pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)


def main():
    df = build_raw()
    print("RAW DATA:", df.shape, "| missing values:\n", df.isna().sum(), sep="\n")
    print("Duplicate rows:", df.duplicated().sum())

    df = df.drop_duplicates().reset_index(drop=True)

    # Impute: median for numeric, mode for categorical
    for col in ("Units_Sold", "Unit_Price"):
        df[col] = df[col].fillna(df[col].median())
    for col in ("Region", "Category"):
        df[col] = df[col].fillna(df[col].mode()[0])

    # Series arithmetic (aligned on index)
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCLEANED DATA:\n", df.to_string())

    print("\nloc  - Electronics rows:\n",
          df.loc[df["Category"] == "Electronics", ["Order_ID", "Product", "Total_Sales"]])
    print("\nloc  - Region North, sales > 50000:\n",
          df.loc[(df["Region"] == "North") & (df["Total_Sales"] > 50000), ["Order_ID", "Total_Sales"]])
    print("\niloc - first 3 rows, columns 0-4:\n", df.iloc[:3, :5])

    print("\nSales by Region:\n",
          df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nSales by Category:\n",
          df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nSales by Region & Category:\n",
          df.groupby(["Region", "Category"]).agg(Total=("Total_Sales", "sum"),
                                                 Orders=("Order_ID", "count")))
    print("\ndescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())


if __name__ == "__main__":
    main()
