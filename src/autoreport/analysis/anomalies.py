import pandas as pd
import numpy as np

def zscore_anomalies(df, threshold=3.0):
    numeric = df.select_dtypes(include="number")
    flags = pd.DataFrame(False, index=df.index, columns=numeric.columns)
    for col in numeric.columns:
        s = numeric[col]
        std = s.std()
        if pd.notna(std) and std != 0:
            flags[col] = ((s - s.mean()).abs() / std) > threshold
    return flags

def iqr_anomalies(df, factor=1.5):
    numeric = df.select_dtypes(include="number")
    flags = pd.DataFrame(False, index=df.index, columns=numeric.columns)
    for col in numeric.columns:
        s = numeric[col]
        q1, q3 = s.quantile(.25), s.quantile(.75)
        iqr = q3-q1
        flags[col] = (s < q1-factor*iqr) | (s > q3+factor*iqr)
    return flags

def anomaly_summary(df, methods=None, threshold=3.0):
    methods = methods or ["zscore", "iqr"]
    result = {}
    if "zscore" in methods:
        flags = zscore_anomalies(df, threshold)
        result["zscore"] = {c: int(flags[c].sum()) for c in flags.columns if flags[c].any()}
    if "iqr" in methods:
        flags = iqr_anomalies(df)
        result["iqr"] = {c: int(flags[c].sum()) for c in flags.columns if flags[c].any()}
    result["total_flagged_rows"] = int(
        pd.concat(
            [zscore_anomalies(df, threshold).any(axis=1),
             iqr_anomalies(df).any(axis=1)], axis=1
        ).any(axis=1).sum()
    )
    return result
