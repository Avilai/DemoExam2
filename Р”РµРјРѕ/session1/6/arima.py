import pandas as pd
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    input_csv = os.path.join(base_dir, "sales_transactions.csv")
    cleaned_csv = os.path.join(base_dir, "sales_transactions_cleaned.csv")

    sales_df = pd.read_csv(input_csv, parse_dates=["date"])

    sales_df["revenue"] = (
        sales_df["quantity"] *
        sales_df["price"]
    )

    daily_sales = (
        sales_df.groupby("date")["revenue"]
        .sum()
        .reset_index()
    )

    daily_sales.columns = ["date", "price"]

    full_dates = pd.date_range(
        start=daily_sales["date"].min(),
        end=daily_sales["date"].max(),
        freq="D"
    )

    daily_sales = (
        daily_sales
        .set_index("date")
        .reindex(full_dates, fill_value=0)
        .rename_axis("date")
        .reset_index()
    )

    print(f"Обработано данных: {len(daily_sales)} дней")

    daily_sales.to_csv(cleaned_csv, index=False)

    print(
        f"✅ Файл '{cleaned_csv}' успешно создан и готов для ARIMA!"
    )

if __name__ == "__main__":
    main()