import pandas as pd
import os

def analyze_data(df, name, products=None, customers=None):
    lines = []
    lines.append(f"=== {name} ===")

    lines.append("\nПервые 5 строк:")
    lines.append(df.head().to_string(index=False))

    lines.append("\nТипы данных столбцов:")
    lines.append(str(df.dtypes))

    lines.append("\nКоличество пропущенных значений в каждом столбце:")
    lines.append(str(df.isnull().sum()))

    if name == "Sales Transactions":
        lines.append("\n--- Аномалии и несоответствия ---")

        dates = pd.to_datetime(df["date"], errors="coerce")
        invalid_dates = dates.isna().sum()
        out_of_range = ((dates < "2020-01-01") | (dates > "2030-12-31")).sum()
        lines.append(f"Недопустимые даты (не парсятся): {invalid_dates}")
        lines.append(f"Даты вне ожидаемого диапазона (2020-2030): {out_of_range}")

        neg_quantity = (df["quantity"] < 0).sum()
        neg_price = (df["price"] < 0).sum()
        lines.append(f"Отрицательные quantity: {neg_quantity}")
        lines.append(f"Отрицательные price: {neg_price}")

        if products is not None:
            invalid_product_ids = (~df["product_id"].isin(products["product_id"])).sum()
            lines.append(f"Недопустимые product_id (нет в products.csv): {invalid_product_ids}")
        if customers is not None:
            invalid_customer_ids = (~df["customer_id"].isin(customers["customer_id"])).sum()
            lines.append(f"Недопустимые customer_id (нет в customers.csv): {invalid_customer_ids}")

        if df["transaction_id"].dtype == object:
            fmt_issues = df["transaction_id"].str.contains(r"^\s|\s$", na=False).sum()
            lines.append(f"Проблемы с форматированием transaction_id (лишние пробелы): {fmt_issues}")

    if name == "Products":
        lines.append("\n--- Аномалии и несоответствия ---")

        neg_price = (df["price"] < 0).sum()
        neg_cost = (df["cost"] < 0).sum()
        lines.append(f"Отрицательные price: {neg_price}")
        lines.append(f"Отрицательные cost: {neg_cost}")

        expected_categories = {"Bakery", "Beverages", "Dairy", "Snacks", "Frozen"}
        if "category" in df.columns:
            unexpected_categories = (~df["category"].str.strip().isin(expected_categories)).sum()
            lines.append(f"Неожиданные значения в category: {unexpected_categories}")

        expected_status = {"Active", "Inactive"}
        if "active_status" in df.columns:
            col = df["active_status"]
            if col.dtype == object:
                unexpected_status = (~col.str.strip().isin(expected_status)).sum()
            else:
                unexpected_status = (~col.isin([True, False])).sum()
            lines.append(f"Неожиданные значения в active_status: {unexpected_status}")

        for col in ["product_name", "category"]:
            if col in df.columns and df[col].dtype == object:
                fmt_issues = df[col].str.contains(r"^\s|\s$", na=False).sum()
                lines.append(f"Проблемы с форматированием '{col}' (лишние пробелы): {fmt_issues}")

        if "release_date" in df.columns:
            dates = pd.to_datetime(df["release_date"], errors="coerce")
            invalid_dates = dates.isna().sum()
            lines.append(f"Недопустимые release_date: {invalid_dates}")

    if name == "Customers":
        lines.append("\n--- Аномалии и несоответствия ---")

        expected_gender = {"M", "F", "Male", "Female"}
        if "gender" in df.columns:
            unexpected_gender = (~df["gender"].str.strip().isin(expected_gender)).sum()
            lines.append(f"Неожиданные значения в gender: {unexpected_gender}")

        expected_member = {"Active", "Inactive"}
        if "member_status" in df.columns:
            unexpected_member = (~df["member_status"].str.strip().isin(expected_member)).sum()
            lines.append(f"Неожиданные значения в member_status: {unexpected_member}")

        expected_churn = {"Churned", "Active"}
        if "churn_status" in df.columns:
            unexpected_churn = (~df["churn_status"].str.strip().isin(expected_churn)).sum()
            lines.append(f"Неожиданные значения в churn_status: {unexpected_churn}")

        for col in ["total_spent", "avg_order_value"]:
            if col in df.columns:
                neg = (df[col] < 0).sum()
                lines.append(f"Отрицательные {col}: {neg}")

        for col in ["join_date", "last_purchase_date"]:
            if col in df.columns:
                dates = pd.to_datetime(df[col], errors="coerce")
                invalid_dates = dates.isna().sum()
                lines.append(f"Недопустимые {col}: {invalid_dates}")

        for col in ["customer_name", "email"]:
            if col in df.columns and df[col].dtype == object:
                fmt_issues = df[col].str.contains(r"^\s|\s$", na=False).sum()
                lines.append(f"Проблемы с форматированием '{col}' (лишние пробелы): {fmt_issues}")

    lines.append("\n" + "-" * 40 + "\n")
    return lines


def main():
    base = os.path.dirname(os.path.abspath(__file__))

    sales = pd.read_csv(os.path.join(base, "sales_transactions.csv"))
    products = pd.read_csv(os.path.join(base, "products.csv"))
    customers = pd.read_csv(os.path.join(base, "customers.csv"))

    report_lines = []
    report_lines += analyze_data(sales, "Sales Transactions", products=products, customers=customers)
    report_lines += analyze_data(products, "Products")
    report_lines += analyze_data(customers, "Customers")

    output_path = os.path.join(base, "Session1_DataExploration.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        for line in report_lines:
            f.write(line + "\n")

    print(f"Анализ завершен. Отчет сохранен в {output_path}")


if __name__ == "__main__":
    main()