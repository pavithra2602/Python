"""
Project 10a - Time Series Forecasting (monthly demand)
Compares 3 approaches on a 12-month hold-out:
   1) Seasonal naive  (same month last year)      <- baseline every forecast must beat
   2) Trend + seasonality linear regression
   3) Gradient boosting on lag features
Then forecasts the next 12 months with the best model.
Run from repo root:  python time-series-and-web-scraping/time_series_forecast.py
Author: Pavithra Menon
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression

ROOT = Path(__file__).resolve().parents[1]
here = Path(__file__).parent
ts = pd.read_csv(ROOT / "data" / "monthly_demand.csv", parse_dates=["month"]).set_index("month")["units_sold"]
H = 12
train, test = ts.iloc[:-H], ts.iloc[-H:]

def mape(a, p): return float(np.mean(np.abs((a - p) / a)) * 100)

def trend_season_X(idx, start):
    t = np.arange(len(idx)) + start
    return np.column_stack([t, pd.get_dummies(idx.month).reindex(columns=range(1, 13), fill_value=0).to_numpy(float)])

# 1) seasonal naive
p_naive = train.iloc[-12:].to_numpy()

# 2) trend + seasonality regression
lr = LinearRegression().fit(trend_season_X(train.index, 0), train)
p_lr = lr.predict(trend_season_X(test.index, len(train)))

# 3) gradient boosting with lag features (recursive forecasting)
def lag_row(hist, month):
    return [hist[-1], hist[-2], hist[-12], np.mean(hist[-12:]), month]

def fit_gb(series):
    h = list(series.to_numpy()); idx = series.index
    X = [lag_row(h[:i], idx[i].month) for i in range(12, len(h))]
    return GradientBoostingRegressor(random_state=0).fit(X, h[12:])

def forecast_gb(model, series, future_idx):
    h = list(series.to_numpy()); out = []
    for d in future_idx:
        out.append(model.predict([lag_row(h, d.month)])[0]); h.append(out[-1])
    return np.array(out)

p_gb = forecast_gb(fit_gb(train), train, test.index)

res = pd.DataFrame({"Model": ["Seasonal naive", "Trend + seasonality (LinReg)", "Gradient boosting (lags)"],
                    "MAPE %": [mape(test.to_numpy(), p) for p in (p_naive, p_lr, p_gb)],
                    "MAE": [np.mean(np.abs(test.to_numpy() - p)) for p in (p_naive, p_lr, p_gb)]}).round(2)
print(res.to_string(index=False))

# ---- final forecast with best model (refit on all data) ----
future = pd.date_range(ts.index[-1] + pd.offsets.MonthBegin(1), periods=12, freq="MS")
best = res.sort_values("MAPE %").iloc[0]["Model"]
if best.startswith("Trend"):
    fc = LinearRegression().fit(trend_season_X(ts.index, 0), ts).predict(trend_season_X(future, len(ts)))
elif best.startswith("Gradient"):
    fc = forecast_gb(fit_gb(ts), ts, future)
else:
    fc = ts.iloc[-12:].to_numpy()
print("\nBest model:", best)

fig, ax = plt.subplots(figsize=(12, 4.8))
ax.plot(ts.index, ts, label="Actual", color="#1F2A5C")
ax.plot(test.index, p_lr, "--", label=f"LinReg hold-out (MAPE {res.iloc[1,1]}%)", color="#e8a317")
ax.plot(future, fc, label=f"Forecast next 12 months ({best})", color="#4c3fb5", lw=2.5)
ax.axvline(test.index[0], color="grey", ls=":")
ax.set(title="Monthly Demand: Actual, Hold-out Validation and Forecast", ylabel="Units sold")
ax.legend(); plt.tight_layout(); plt.savefig(here / "forecast.png", dpi=130)
pd.DataFrame({"month": future.date, "forecast_units": fc.round(0)}).to_csv(here / "forecast_next_12_months.csv", index=False)
print("Saved forecast.png and forecast_next_12_months.csv")
