from autoreport.visualization.factory import ChartFactory

def test_supported_types():
    assert ChartFactory.SUPPORTED == {"bar","line","pie","scatter","heatmap","histogram"}

def test_chart_factory(sample_df, tmp_path):
    p = ChartFactory.create_static(sample_df, {"type":"line","x":"date","y":"sales"}, tmp_path)
    assert p.exists()
