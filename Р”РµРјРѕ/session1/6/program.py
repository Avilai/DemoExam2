import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    input_csv = os.path.join(base_dir, "sales_transactions.csv")
    cleaned_csv = os.path.join(base_dir, "sales_transactions_cleaned.csv")
    forecast_csv = os.path.join(base_dir, "Session1_SalesForecast.csv")

    sales_raw = pd.read_csv(
        input_csv,
        parse_dates=["date"]
    )

    sales_raw["revenue"] = (
        sales_raw["quantity"] *
        sales_raw["price"]
    )

    daily_sales_raw = (
        sales_raw.groupby("date")["revenue"]
        .sum()
        .reset_index()
    )

    daily_sales_raw.columns = ["date", "price"]

    full_dates = pd.date_range(
        start=daily_sales_raw["date"].min(),
        end=daily_sales_raw["date"].max(),
        freq="D"
    )

    daily_sales_raw = (
        daily_sales_raw
        .set_index("date")
        .reindex(full_dates, fill_value=0)
        .rename_axis("date")
        .reset_index()
    )

    daily_sales_raw.to_csv(cleaned_csv, index=False)

    print(
        f"Данных для обучения: {len(daily_sales_raw)} дней"
    )

    sales_df = daily_sales_raw.set_index("date")

    daily_sales = (
        sales_df["price"]
        .asfreq("D")
        .fillna(0)
    )

    train = daily_sales[:-30]
    test = daily_sales[-30:]

    model = ARIMA(train, order=(1, 1, 1))
    model_fit = model.fit()

    forecast_test = model_fit.forecast(steps=30)
    forecast_test.index = test.index

    mae = mean_absolute_error(
        test,
        forecast_test
    )

    print(
        f"Средняя абсолютная погрешность (MAE): {mae:.2f}"
    )

    future_forecast = model_fit.forecast(steps=30)

    future_dates = pd.date_range(
        start=daily_sales.index[-1] + pd.Timedelta(days=1),
        periods=30,
        freq="D"
    )

    forecast_df = pd.DataFrame({
        "Date": future_dates.strftime("%Y-%m-%d"),
        "Predicted_Sales": future_forecast.values
    })

    forecast_df.to_csv(
        forecast_csv,
        index=False
    )

    print(
        f"🤖 Прогноз успешно сохранён в: {forecast_csv}"
    )

if __name__ == "__main__":
    main()