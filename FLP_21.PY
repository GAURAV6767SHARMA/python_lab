
import pandas as pd

def main():
    n = int(input())

    records = []

    for i in range(n):
        category, value = input().split()
        records.append({
            "category": category,
            "value": value
        })

    df = pd.DataFrame(records)

    # Convert values into numeric data
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    # Count missing values
    missing_count = df["value"].isna().sum()

    # Fill missing values with category-wise mean
    df["value"] = df["value"].fillna(
        df.groupby("category")["value"].transform("mean")
    )

    # Display number of filled values
    print("Missing Values Filled:", missing_count)

    # Calculate and display category-wise averages
    averages = df.groupby("category")["value"].mean().sort_index()

    print("Category-wise Averages:")
    for category, average in averages.items():
        print(f"{category}: {average:.2f}")

    # Save cleaned data
    df.to_csv("cleaned_data.csv", index=False)


if __name__ == "__main__":
    main()
