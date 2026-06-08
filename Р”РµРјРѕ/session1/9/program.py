import pandas as pd
import os

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))
    output_path = base_path

    input_file = os.path.join(
        base_path,
        "sales_transactions_cleaned.csv"
    )

    sales = pd.read_csv(input_file)

    sales["total_amount"] = (
        sales["price"] *
        sales["quantity"]
    )

    avg_order_value = sales.groupby(
        "customer_id"
    ).agg(
        avg_order_value=(
            "total_amount",
            "mean"
        )
    ).reset_index()

    sales["transaction_date"] = pd.to_datetime(
        sales["transaction_date"],
        errors="coerce"
    )

    sales["year_month"] = (
        sales["transaction_date"]
        .dt.to_period("M")
    )

    freq = (
        sales.groupby(
            ["customer_id", "year_month"]
        )
        .size()
        .groupby("customer_id")
        .mean()
        .reset_index()
    )

    freq.rename(
        columns={0: "purchase_frequency"},
        inplace=True
    )

    cltv = avg_order_value.merge(
        freq,
        on="customer_id"
    )

    cltv["cltv"] = (
        cltv["avg_order_value"] *
        cltv["purchase_frequency"] *
        36
    )

    cltv["cltv"] = cltv["cltv"].round(2)

    os.makedirs(
        output_path,
        exist_ok=True
    )

    output_file = os.path.join(
        output_path,
        "Session1_CLTV.csv"
    )

    cltv[
        ["customer_id", "cltv"]
    ].to_csv(
        output_file,
        index=False
    )

    print(
        f"✅ Расчет CLTV завершен! Файл сохранен в: {output_file}"
    )

if __name__ == "__main__":
    main()