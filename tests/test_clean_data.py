import pandas as pd
from src.cleaning_data import cleaned_cars_df
from src.cleaning_data import cleaned_fuel_df

def test_cleaned_cars_df(monkeypatch):
    raw = pd.DataFrame({
        "brand": ["Honda", "Honda", None, "Toyota"],
        "model": ["Civic", "Civic", "Corolla", None],
        "year": [2010, 2010, 2012, 2015],
        "price": [15000, 15000, 12000, None],
    })


    monkeypatch.setattr(pd.DataFrame, "to_csv", lambda self, path: None)

    df = cleaned_cars_df(raw)


    assert len(df) == 1
    assert "name" in df.columns
    assert df.iloc[0]["name"] == "hondacivic"


def test_cleaned_fuel_df(monkeypatch):
    raw = pd.DataFrame({
        "brand": ["Ford", "Ford", None],
        "model": ["Focus", "Focus", "Fiesta"],
        "year": [2012, 2012, 2015],
        "fuelEfficiency": [28, 28, None],
    })

    monkeypatch.setattr(pd.DataFrame, "to_csv", lambda self, path: None)

    df = cleaned_fuel_df(raw)

    assert len(df) == 1
    assert "name" in df.columns
    assert df.iloc[0]["name"] == "fordfocus"