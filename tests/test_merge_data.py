import pandas as pd
from src.merge_data import merge_dataframes

def test_merge_dataframes(monkeypatch):
    # Cars dataset
    cars_df = pd.DataFrame({
        "name": ["hondacivic", "toyotacorolla"],
        "year": [2010, 2015],
        "price": [15000, 12000],
        "brand": ["Honda", "Toyota"],
        "model": ["Civic", "Corolla"]
    })

    # Fuel dataset
    fuel_df = pd.DataFrame({
        "name": ["hondacivic", "toyotacorolla"],
        "year": [2010, 2015],
        "fuelEfficiency": [30, 35],
    })

    monkeypatch.setattr(pd.DataFrame, "to_csv", lambda self, path, **kwargs: None)

    merged = merge_dataframes(cars_df, fuel_df)

    assert "fuelEfficiency" in merged.columns
    assert merged.shape[0] == 2
    honda_eff = merged.loc[(merged["brand"] == "Honda") & (merged["model"] == "Civic"), "fuelEfficiency"].iloc[0]
    toyota_eff = merged.loc[(merged["brand"] == "Toyota") & (merged["model"] == "Corolla"), "fuelEfficiency"].iloc[0]

    assert honda_eff == 30
    assert toyota_eff == 35