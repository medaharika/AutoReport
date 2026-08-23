from pathlib import Path
import json
import sqlite3
import pandas as pd
import requests
from .base import DataSource

class CSVAdapter(DataSource):
    def __init__(self, source): self.source = Path(source)
    def read(self): return pd.read_csv(self.source)

class ExcelAdapter(DataSource):
    def __init__(self, source): self.source = Path(source)
    def read(self): return pd.read_excel(self.source)

class JSONAdapter(DataSource):
    def __init__(self, source): self.source = Path(source)
    def read(self):
        with self.source.open(encoding="utf-8") as f:
            data = json.load(f)
        return pd.json_normalize(data)

class SQLiteAdapter(DataSource):
    def __init__(self, source, query=None):
        self.source, self.query = Path(source), query or "SELECT * FROM data"
    def read(self):
        with sqlite3.connect(self.source) as conn:
            return pd.read_sql_query(self.query, conn)

class RESTAPIAdapter(DataSource):
    def __init__(self, source, timeout=20):
        self.source, self.timeout = source, timeout
    def read(self):
        response = requests.get(self.source, timeout=self.timeout)
        response.raise_for_status()
        return pd.json_normalize(response.json())

def create_adapter(source: str, source_type: str | None = None, query: str | None = None) -> DataSource:
    kind = (source_type or Path(source).suffix.lower().lstrip(".")).lower()
    mapping = {
        "csv": CSVAdapter,
        "xlsx": ExcelAdapter,
        "xls": ExcelAdapter,
        "json": JSONAdapter,
        "sqlite": SQLiteAdapter,
        "db": SQLiteAdapter,
        "api": RESTAPIAdapter,
        "url": RESTAPIAdapter,
    }
    if kind not in mapping:
        raise ValueError(f"Unsupported source type: {kind}")
    cls = mapping[kind]
    return cls(source, query) if cls is SQLiteAdapter else cls(source)
