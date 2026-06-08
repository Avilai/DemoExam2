import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    sales_path = os.path.join(base_dir, 'sales_transactions.csv')
    products_path = os.path.join(base_dir, 'products.csv')

    sales = pd.read_csv(sales_path, parse_dates=['date'])
    products = pd.read_csv(products_path)

    bc_products = products[
        products['название'].str.contains('Belle Croissant Lyonnais', case=False)
    ]

    sales_bc = sales[
        sales['product_id'].isin(bc_products['product_id'])
    ].copy()

    sales_bc['month'] = sales_bc['date'].dt.to_period('M')
    sales_bc['total_price'] = sales_bc['quantity'] * sales_bc['price']

    monthly_summary = sales_bc.groupby('month').agg(
        total_revenue=('total_price', 'sum'),
        transaction_count=('transaction_id', 'nunique')
    ).reset_index()

    monthly_summary['avg_order_value'] = (
        monthly_summary['total_revenue'] /
        monthly_summary['transaction_count']
    )

    pdf_path = os.path.join(base_dir, 'Session1_SalesTrends.pdf')

    with PdfPages(pdf_path) as pdf:
        plt.figure(figsize=(10, 6))
        plt.plot(
            monthly_summary['month'].astype(str),
            monthly_summary['total_revenue'],
            marker='o'
        )
        plt.title('Общий доход от продаж за месяц')
        plt.xlabel('Месяц')
        plt.ylabel('Доход')
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig()
        plt.close()

        plt.figure(figsize=(10, 6))
        plt.plot(
            monthly_summary['month'].astype(str),
            monthly_summary['transaction_count'],
            marker='o',
            color='orange'
        )
        plt.title('Количество транзакций в месяц')
        plt.xlabel('Месяц')
        plt.ylabel('Количество транзакций')
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig()
        plt.close()

        plt.figure(figsize=(10, 6))
        plt.plot(
            monthly_summary['month'].astype(str),
            monthly_summary['avg_order_value'],
            marker='o',
            color='green'
        )
        plt.title('Средняя стоимость заказа в месяц')
        plt.xlabel('Месяц')
        plt.ylabel('Средняя стоимость заказа')
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig()
        plt.close()

        top3 = monthly_summary.nlargest(
            3,
            'total_revenue'
        )[['month', 'total_revenue']]

        fig, ax = plt.subplots(figsize=(6, 2))
        ax.axis('tight')
        ax.axis('off')

        table_data = top3.copy()
        table_data['month'] = table_data['month'].astype(str)

        table = ax.table(
            cellText=table_data.values,
            colLabels=['Месяц', 'Общая выручка'],
            loc='center'
        )

        table.auto_set_font_size(False)
        table.set_fontsize(12)

        pdf.savefig()
        plt.close()

    print(f"Анализ графиков завершен. PDF-отчет сохранен в: {pdf_path}")

if __name__ == "__main__":
    main()