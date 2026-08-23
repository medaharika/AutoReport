from autoreport.ingestion.adapters import create_adapter

def test_csv_adapter():
    df = create_adapter("data/sales.csv").read()
    assert len(df) > 0

def test_sqlite_adapter():
    df = create_adapter("data/sample.db", "sqlite", "SELECT * FROM sales LIMIT 5").read()
    assert len(df) == 5
