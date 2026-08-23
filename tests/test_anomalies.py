from autoreport.analysis.anomalies import zscore_anomalies, iqr_anomalies

def test_zscore_detects_extreme():
    import pandas as pd
    df = pd.DataFrame({"x":[1,2,3,4,100]})
    assert zscore_anomalies(df, 1.5)["x"].any()

def test_iqr_detects_outlier():
    import pandas as pd
    df = pd.DataFrame({"x":[1,2,3,4,100]})
    assert iqr_anomalies(df)["x"].any()
