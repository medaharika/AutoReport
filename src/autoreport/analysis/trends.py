import pandas as pd
import numpy as np

def trend_analysis(df, date_column, value_column, moving_average_window=7):
    if date_column not in df or value_column not in df:
        return {"available": False, "reason": "Date/value column not found."}
    work = df[[date_column, value_column]].copy()
    work[date_column] = pd.to_datetime(work[date_column], errors="coerce")
    work[value_column] = pd.to_numeric(work[value_column], errors="coerce")
    work = work.dropna().sort_values(date_column)
    if len(work) < 2:
        return {"available": False, "reason": "At least two valid observations are required."}
    window = max(2, int(moving_average_window or 7))
    work["moving_average"] = work[value_column].rolling(window, min_periods=1).mean()
    first, last = float(work[value_column].iloc[0]), float(work[value_column].iloc[-1])
    growth = ((last-first)/abs(first)*100) if first != 0 else None
    direction = "Increasing" if last > first else "Decreasing" if last < first else "Stable"
    return {
        "available": True,
        "date_column": date_column,
        "value_column": value_column,
        "direction": direction,
        "growth_rate": growth,
        "moving_average_window": window,
        "data": work,
    }

def seasonality_summary(df, date_column, value_column):
    if date_column not in df or value_column not in df:
        return {"available": False}
    work = df[[date_column, value_column]].copy()
    work[date_column] = pd.to_datetime(work[date_column], errors="coerce")
    work[value_column] = pd.to_numeric(work[value_column], errors="coerce")
    work = work.dropna()
    if len(work) < 12:
        return {"available": False, "reason": "Insufficient observations for a useful seasonality summary."}
    work["month"] = work[date_column].dt.month
    monthly = work.groupby("month")[value_column].mean()
    return {"available": True, "monthly_average": monthly.to_dict()}
