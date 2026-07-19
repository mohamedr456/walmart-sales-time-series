# Time Series Breakdown of Retail Sales — Walmart

> 45 stores, 81 departments, 143 weeks, **$6.74B** in sales — decomposed into trend, seasonality, and holiday effects, and forecast with a **1.59% MAPE** on a real holdout.

A time-series analytics project on the classic [Walmart sales dataset](https://www.kaggle.com/datasets/aslanahmedov/walmart-sales-forecast) (Walmart Recruiting competition data, 2010–2012).

## Key findings

| Finding | Number |
|---|---|
| Underlying trend (13-week rolling mean) | flat at ~$45–47M/week — seasonal business, not a growing one |
| Thanksgiving / Black Friday week | **+43%** vs an ordinary week ($66M vs $46M) |
| Pre-Christmas week | **+70%** vs an ordinary week ($79M vs $46M) |
| Average holiday-week uplift (all 4 flagged holidays) | only **+7.1%** — the effect is really just Nov/Dec |
| Revenue concentration | top 5 of 81 departments = **29%** of all revenue |
| Forecast (Holt-Winters, 13-week holdout) | **MAPE 1.59%** vs seasonal-naive 2.04% and naive 4.78% |

![Trend with rolling means](figures/trend_rolling_means.png)
![Holdout forecast](figures/forecast_holdout.png)

## What makes this analysis senior-grade

- **Rolling means used deliberately** — 4-week for noise, 13-week (quarter) for trend, and the conclusion drawn from them: the raw line's drama is calendar, not growth.
- **Seasonality shown two ways** — month-of-year profile and an ISO-week year-over-year overlay proving the pattern repeats.
- **Holiday effect quantified, not eyeballed** — including the honest finding that the average "holiday uplift" (+7.1%) is misleading: Super Bowl and Labor Day barely move; Thanksgiving (+43%) and pre-Christmas (+70%) carry everything.
- **Department × month heatmap** — pinpoints which product lines drive the year-end spike.
- **Forecasting with a holdout, against baselines** — Holt-Winters (additive trend, 52-week additive seasonality) is only trusted because it beats the seasonal-naive baseline on the last 13 held-out weeks. A forecast without a measured error is a drawing.

## What's inside

- [`notebooks/walmart_sales_time_series.ipynb`](notebooks/walmart_sales_time_series.ipynb) — audit → trend & rolling means → seasonality → holiday quantification → store/department breakdown → holdout-evaluated forecast → executive summary.
- `figures/` — exported charts (trend, seasonality, breakdowns, department heatmap, forecast).
- `scripts/download_data.py` — fetches the dataset via `kagglehub`.

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
jupyter notebook notebooks/walmart_sales_time_series.ipynb
```

## Tools

Python (pandas, NumPy) · statsmodels (Holt-Winters) · seaborn/matplotlib · Jupyter

---
*Built as part of the Elevvo Data Analytics Internship — Level 3 Task 7.*
