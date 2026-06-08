import pandas as pd
import numpy as np
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    sales_df = pd.read_csv(os.path.join(base_dir, "sales_transactions.csv"))
    products_df = pd.read_csv(os.path.join(base_dir, "products.csv"))
    customers_df = pd.read_csv(os.path.join(base_dir, "customers.csv"))

    sales_cleaned = sales_df.copy()
    sales_cleaned["date"] = pd.to_datetime(sales_cleaned["date"], errors="coerce")
    sales_cleaned.dropna(subset=["date"], inplace=True)
    sales_cleaned = sales_cleaned[sales_cleaned["customer_id"].isin(customers_df["customer_id"])]
    sales_cleaned = sales_cleaned[sales_cleaned["product_id"].isin(products_df["product_id"])]
    sales_cleaned = sales_cleaned[sales_cleaned["quantity"] > 0]
    sales_cleaned["price"] = sales_cleaned["price"].round(2)
    sales_cleaned.drop_duplicates(inplace=True)

    sales_out = os.path.join(base_dir, "sales_transactions_cleaned.csv")
    sales_cleaned.to_csv(sales_out, index=False)

    products_cleaned = products_df.copy()
    products_cleaned["category"] = products_cleaned["category"].str.strip().str.title()
    products_cleaned.drop_duplicates(subset=["product_id"], inplace=True)
    products_cleaned = products_cleaned[products_cleaned["price"] >= products_cleaned["cost"]]
    products_cleaned["release_date"] = pd.to_datetime(products_cleaned["release_date"], errors="coerce")
    products_cleaned.dropna(subset=["release_date"], inplace=True)

    for col in ["product_name", "ingredients", "seasonal_indicator", "active_status"]:
        products_cleaned[col] = products_cleaned[col].astype(str).str.strip()

    products_out = os.path.join(base_dir, "products_cleaned.csv")
    products_cleaned.to_csv(products_out, index=False)

    customers_cleaned = customers_df.copy()
    customers_cleaned["gender"] = customers_cleaned["gender"].str.upper().replace(
        {"FEMALE": "F", "MALE": "M"}
    )
    customers_cleaned["member_status"] = customers_cleaned["member_status"].str.title()
    customers_cleaned["churn_status"] = customers_cleaned["churn_status"].str.title()

    for col in ["join_date", "last_purchase_date"]:
        customers_cleaned[col] = pd.to_datetime(customers_cleaned[col], errors="coerce")

    customers_cleaned.dropna(subset=["customer_id", "customer_name"], inplace=True)
    customers_cleaned.drop_duplicates(subset=["customer_id"], inplace=True)
    customers_cleaned = customers_cleaned[
        customers_cleaned["total_spent"] >= customers_cleaned["avg_order_value"]
    ]

    customers_cleaned["email"] = customers_cleaned["email"].str.lower().str.strip()
    customers_cleaned["phone_number"] = (
        customers_cleaned["phone_number"]
        .astype(str)
        .str.replace(" ", "")
        .str.replace("-", "")
    )

    customers_out = os.path.join(base_dir, "customers_cleaned.csv")
    customers_cleaned.to_csv(customers_out, index=False)

    print("Очистка завершена. Файлы сохранены:")
    print(f" - {sales_out}")
    print(f" - {products_out}")
    print(f" - {customers_out}")

if __name__ == "__main__":
    main()