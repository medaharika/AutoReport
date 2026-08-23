from autoreport.analysis.statistics import summary_statistics, group_by_analysis, correlation_matrix

def test_summary(sample_df):
    r = summary_statistics(sample_df)
    assert r["rows"] == 10
    assert "sales" in r["numeric"]

def test_groupby(sample_df):
    r = group_by_analysis(sample_df, ["region"], ["sales"])
    assert len(r) == 2

def test_correlation(sample_df):
    r = correlation_matrix(sample_df)
    assert r is not None
    assert "sales" in r.columns
