from autoreport.config import load_template, ConfigError

def test_template_valid():
    t = load_template("templates/sales.yaml")
    assert t["name"] == "Sales Report"

def test_missing_template():
    try:
        load_template("missing.yaml")
    except ConfigError:
        assert True
    else:
        assert False
