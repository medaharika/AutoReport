import pandas as pd

def summary_statistics(df: pd.DataFrame) -> dict:
    numeric = df.select_dtypes(include="number")
    result = {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "missing_values": int(df.isna().sum().sum()),
        "numeric": {},
    }
    for col in numeric.columns:
        s = numeric[col].dropna()
        if s.empty: continue
        result["numeric"][col] = {
            "mean": float(s.mean()),
            "median": float(s.median()),
            "std": float(s.std(ddof=1)) if len(s) > 1 else 0.0,
            "min": float(s.min()),
            "max": float(s.max()),
            "p25": float(s.quantile(.25)),
            "p75": float(s.quantile(.75)),
        }
    return result

def group_by_analysis(df, columns, metrics=None):
    columns = columns or []
    if not columns: return None
    metrics = metrics or list(df.select_dtypes(include="number").columns)
    valid = [c for c in metrics if c in df.columns]
    if not valid: return df.groupby(columns, dropna=False).size().reset_index(name="count")
    out = df.groupby(columns, dropna=False)[valid].agg(["sum", "mean", "count", "min", "max"])
    return out.reset_index()

def correlation_matrix(df):
    numeric = df.select_dtypes(include="number")
    if numeric.shape[1] < 2: return None
    return numeric.corr(numeric_only=True)
