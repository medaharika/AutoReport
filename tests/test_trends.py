from autoreport.analysis.trends import trend_analysis

def test_trend(sample_df):
    r = trend_analysis(sample_df, "date", "sales", 3)
    assert r["available"]
    assert r["direction"] == "Increasing"
    assert r["growth_rate"] > 0
