import pandas as pd
import pytest

@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "date": pd.date_range("2026-01-01", periods=10),
        "region": ["A","B"]*5,
        "sales": [10,12,11,14,13,16,15,18,17,20],
        "quantity": range(1,11),
    })
