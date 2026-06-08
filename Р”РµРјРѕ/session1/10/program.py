import pandas as pd
import os

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))

    customers_file = os.path.join(
        base_path,
        "customers_cleaned.csv"
    )

    cltv_file = os.path.join(
        base_path,
        "Session1_CLTV.csv"
    )

    customers = pd.read_csv(customers_file)
    cltv = pd.read_csv(cltv_file)

    data = customers.merge(
        cltv,
        on="customer_id",
        how="left"
    )

    data["cltv"] = data["cltv"].fillna(0)

    total_customers = len(data)

    if data["churn_status"].dtype == "object":
        is_churned = data["churn_status"].str.strip().str.title().isin(
            ["Churned", "Yes", "True", "1"]
        )
    else:
        is_churned = data["churn_status"] == 1

    churned_customers = is_churned.sum()

    churn_rate = (
        churned_customers / total_customers * 100
        if total_customers > 0 else 0
    )

    churn_rate = round(churn_rate, 2)

    avg_cltv_churned = round(
        data[is_churned]["cltv"].mean(),
        2
    )

    avg_cltv_active = round(
        data[~is_churned]["cltv"].mean(),
        2
    )

    result = pd.DataFrame({
        "churn_rate": [churn_rate],
        "avg_cltv_churned": [avg_cltv_churned],
        "avg_cltv_active": [avg_cltv_active]
    })

    output_file = os.path.join(
        base_path,
        "Session1_Churn_Analysis.csv"
    )

    result.to_csv(output_file, index=False)

    print(
        f"✅ Анализ оттока завершен! Файл сохранен в: {output_file}"
    )

if __name__ == "__main__":
    main()