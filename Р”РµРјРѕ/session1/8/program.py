import pandas as pd
import os

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))

    products = pd.read_csv(
        os.path.join(base_path, "products.csv")
    )

    sales = pd.read_csv(
        os.path.join(base_path, "sales_transactions.csv")
    )

    sales_df = sales.copy()

    sales_df["revenue"] = (
        sales_df["quantity"] *
        sales_df["price"]
    )

    product_sales = sales_df.groupby("product_id").agg(
        total_quantity_sold=pd.NamedAgg(
            column="quantity",
            aggfunc="sum"
        ),
        total_revenue=pd.NamedAgg(
            column="revenue",
            aggfunc="sum"
        )
    ).reset_index()

    product_sales = product_sales.merge(
        products[["product_id", "cost"]],
        on="product_id",
        how="left"
    )

    product_sales["total_cost"] = (
        product_sales["total_quantity_sold"] *
        product_sales["cost"]
    )

    product_sales["profit_margin"] = (
        product_sales["total_revenue"] -
        product_sales["total_cost"]
    ) / product_sales["total_revenue"]

    product_sales["total_revenue"] = (
        product_sales["total_revenue"]
        .map(lambda x: float(f"{x:.3f}"))
    )

    product_sales["total_cost"] = (
        product_sales["total_cost"]
        .map(lambda x: float(f"{x:.3f}"))
    )

    product_sales["profit_margin"] = (
        product_sales["profit_margin"]
        .map(lambda x: float(f"{x:.3f}"))
    )

    performance_out = os.path.join(
        base_path,
        "Session5_Product_Performance.csv"
    )

    product_sales.to_csv(
        performance_out,
        index=False
    )

    print(f"Файл сохранен: {performance_out}")

    avg_quantity = (
        product_sales["total_quantity_sold"]
        .mean()
    )

    avg_price = products["price"].mean()

    product_sales = product_sales.merge(
        products[["product_id", "price"]],
        on="product_id",
        how="left"
    )

    product_sales["price_elasticity_of_demand"] = (
        product_sales["total_quantity_sold"] / avg_quantity
    ) / (
        product_sales["price"] / avg_price
    )

    product_sales["price_elasticity_of_demand"] = (
        product_sales["price_elasticity_of_demand"]
        .map(lambda x: float(f"{x:.3f}"))
    )

    def suggest_price_change(ped):
        if ped > 1.0:
            return "-5%"
        else:
            return "+3%"

    product_sales["suggested_price_change"] = (
        product_sales["price_elasticity_of_demand"]
        .apply(suggest_price_change)
    )

    price_analysis_out = os.path.join(
        base_path,
        "Session5_Price_Analysis.csv"
    )

    product_sales[
        [
            "product_id",
            "price_elasticity_of_demand",
            "suggested_price_change"
        ]
    ].to_csv(
        price_analysis_out,
        index=False
    )

    print(f"Файл сохранен: {price_analysis_out}")

if __name__ == "__main__":
    main()