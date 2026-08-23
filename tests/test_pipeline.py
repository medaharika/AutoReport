from autoreport.pipeline import generate_report

def test_pipeline_html(tmp_path):
    result = generate_report("data/sales.csv", "templates/sales.yaml", "html", tmp_path)
    assert "html" in result
    assert tmp_path.joinpath("html/sales_report.html").exists()
