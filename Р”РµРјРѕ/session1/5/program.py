import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    customers_path = os.path.join(base_dir, "customers.csv")
    products_path = os.path.join(base_dir, "products.csv")
    sales_path = os.path.join(base_dir, "sales_transactions.csv")

    customers_df = pd.read_csv(customers_path)
    products_df = pd.read_csv(products_path)
    sales_df = pd.read_csv(sales_path)

    age_bins = [18, 24, 34, 44, 100]
    age_labels = ["18-24", "25-34", "35-44", "45+"]

    customers_df["age_group"] = pd.cut(
        customers_df["age"],
        bins=age_bins,
        labels=age_labels,
        right=True
    )

    age_distribution = (
        customers_df["age_group"]
        .value_counts()
        .sort_index()
    )

    gender_distribution = (
        customers_df["gender"]
        .value_counts(normalize=True) * 100
    )

    avg_spent_loyalty = (
        customers_df.groupby("loyalty_status")["total_spent"]
        .mean()
    )

    pdf_out = os.path.join(
        base_dir,
        "Session1_CustomerAnalysis.pdf"
    )

    with PdfPages(pdf_out) as pdf:
        plt.figure(figsize=(8, 5))

        age_distribution.plot(
            kind='bar',
            color='skyblue'
        )

        plt.title(
            "Распределение заказчиков по возрастным группам"
        )
        plt.xlabel("Возрастная группа")
        plt.ylabel("Количество заказчиков")
        plt.xticks(rotation=0)
        plt.tight_layout()

        pdf.savefig()
        plt.close()

        fig, ax = plt.subplots(figsize=(8, 2))
        ax.axis('off')

        tbl = ax.table(
            cellText=[
                ["% заказчиков"] +
                [f"{v:.1f}%" for v in gender_distribution]
            ],
            colLabels=[""] + list(gender_distribution.index),
            loc='center',
            cellLoc='center'
        )

        tbl.auto_set_font_size(False)
        tbl.set_fontsize(12)
        tbl.scale(1, 2)

        ax.set_title(
            "Процентное распределение заказчиков по полу",
            pad=20
        )

        plt.tight_layout()
        pdf.savefig()
        plt.close()

        fig, ax = plt.subplots(figsize=(8, 2))
        ax.axis('off')

        tbl2 = ax.table(
            cellText=[
                ["Средние расходы"] +
                [f"{v:.2f}" for v in avg_spent_loyalty]
            ],
            colLabels=[""] + list(avg_spent_loyalty.index),
            loc='center',
            cellLoc='center'
        )

        tbl2.auto_set_font_size(False)
        tbl2.set_fontsize(12)
        tbl2.scale(1, 2)

        ax.set_title(
            "Средние расходы на одного заказчика по уровню лояльности",
            pad=20
        )

        plt.tight_layout()
        pdf.savefig()
        plt.close()

    print(
        f"✅ PDF-отчёт успешно создан и сохранен в: {pdf_out}"
    )

if __name__ == "__main__":
    main()