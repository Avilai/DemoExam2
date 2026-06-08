import pandas as pd
from sklearn.cluster import KMeans
from collections import Counter, defaultdict
import os

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))

    customers = pd.read_csv(
        os.path.join(base_path, "customers.csv")
    )

    sales = pd.read_csv(
        os.path.join(base_path, "sales_transactions.csv")
    )

    products = pd.read_csv(
        os.path.join(base_path, "products.csv")
    )

    customer_stats = sales.groupby("customer_id").agg(
        total_purchases=("transaction_id", "count"),
        avg_purchase_value=("total_price", "mean")
    ).reset_index()

    customers = customers.merge(
        customer_stats,
        on="customer_id",
        how="left"
    )

    customers["total_purchases"] = (
        customers["total_purchases"].fillna(0)
    )

    customers["avg_purchase_value"] = (
        customers["avg_purchase_value"].fillna(0)
    )

    kmeans = KMeans(
        n_clusters=3,
        random_state=42
    )

    customers["cluster_label"] = (
        kmeans.fit_predict(
            customers[
                ["total_purchases", "avg_purchase_value"]
            ]
        ) + 1
    )

    transaction_products = (
        sales.groupby("transaction_id")["product_id"]
        .apply(list)
    )

    product_cooccurrence = defaultdict(Counter)

    for products_list in transaction_products:
        for i in products_list:
            for j in products_list:
                if i != j:
                    product_cooccurrence[i][j] += 1

    recommended_products = {}

    for cluster in customers["cluster_label"].unique():
        cluster_customers = customers[
            customers["cluster_label"] == cluster
        ]["customer_id"]

        cluster_sales = sales[
            sales["customer_id"].isin(cluster_customers)
        ]

        customer_products = (
            cluster_sales.groupby("customer_id")["product_id"]
            .apply(set)
            .to_dict()
        )

        cluster_product_counts = Counter(
            cluster_sales["product_id"]
        )

        for customer_id in cluster_customers:
            purchased = customer_products.get(
                customer_id,
                set()
            )

            recommendations = [
                prod
                for prod, _ in cluster_product_counts.most_common()
                if prod not in purchased
            ][:3]

            if len(recommendations) < 3:
                for prod in purchased:
                    for co_prod, _ in product_cooccurrence[
                        prod
                    ].most_common():
                        if (
                            co_prod not in purchased
                            and co_prod not in recommendations
                        ):
                            recommendations.append(co_prod)

                        if len(recommendations) == 3:
                            break

                    if len(recommendations) == 3:
                        break

            recommended_products[
                customer_id
            ] = recommendations

    output_df = pd.DataFrame({
        "customer_id": customers["customer_id"],
        "cluster_label": customers["cluster_label"],
        "recommended_product_1": [
            recommended_products[c][0]
            if len(
                recommended_products.get(c, [])
            ) > 0
            else None
            for c in customers["customer_id"]
        ],
        "recommended_product_2": [
            recommended_products[c][1]
            if len(
                recommended_products.get(c, [])
            ) > 1
            else None
            for c in customers["customer_id"]
        ]
    })

    output_path = os.path.join(
        base_path,
        "Session5_Segmentation_and_Recommendations.csv"
    )

    output_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"✅ Файл успешно создан и сохранен в: {output_path}"
    )

if __name__ == "__main__":
    main()