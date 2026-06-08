import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    products_path = os.path.join(base_dir, 'products.csv')
    sales_path = os.path.join(base_dir, 'sales_transactions.csv')

    products = pd.read_csv(products_path)
    sales = pd.read_csv(sales_path)

    sales['revenue'] = sales['quantity'] * sales['price']

    sales_summary = sales.groupby('product_id').agg({
        'quantity': 'sum',
        'revenue': 'sum'
    }).reset_index()

    df = pd.merge(sales_summary, products, on='product_id')

    df['profit_margin'] = df['price'] - df['cost']

    category_revenue = df.groupby('category')['revenue'].sum()

    plt.figure(figsize=(8, 6))
    category_revenue.plot(
        kind='bar',
        color=['#FFA07A', '#20B2AA', '#9370DB']
    )
    plt.title('Общий доход по категориям продуктов')
    plt.ylabel('Общий доход')
    plt.xlabel('Категория продукта')
    plt.xticks(rotation=0)
    plt.tight_layout()

    img_out = os.path.join(base_dir, 'category_revenue.png')
    plt.savefig(img_out)
    plt.close()

    top3 = df.sort_values(
        by='quantity',
        ascending=False
    ).head(3)

    top3_table = top3[['name', 'quantity', 'revenue']]

    pdf_out = os.path.join(
        base_dir,
        'Session1_ProductPerformance.pdf'
    )

    with PdfPages(pdf_out) as pdf:
        fig, ax = plt.subplots(figsize=(8, 6))

        category_revenue.plot(
            kind='bar',
            color=['#FFA07A', '#20B2AA', '#9370DB'],
            ax=ax
        )

        ax.set_title('Общий доход по категориям продуктов')
        ax.set_ylabel('Общий доход')
        ax.set_xlabel('Категория продукта')
        ax.set_xticklabels(
            category_revenue.index,
            rotation=0
        )

        plt.tight_layout()
        pdf.savefig()
        plt.close()

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.axis('off')
        ax.axis('tight')

        table_data = top3_table.rename(columns={
            'name': 'Название продукта',
            'quantity': 'Общее количество',
            'revenue': 'Общая выручка'
        })

        table = ax.table(
            cellText=table_data.values,
            colLabels=table_data.columns,
            cellLoc='center',
            loc='center'
        )

        table.auto_set_font_size(False)
        table.set_fontsize(12)
        table.scale(1, 2)

        ax.set_title(
            'Топ-3 самых продаваемых продукта',
            fontsize=14,
            pad=20
        )

        pdf.savefig()
        plt.close()

    print("✅ Создание отчетов завершено!")
    print(f" - Картинка сохранена в: {img_out}")
    print(f" - PDF-отчет сохранен в: {pdf_out}")

if __name__ == "__main__":
    main()