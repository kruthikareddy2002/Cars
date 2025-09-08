import pandas as pd
from src.generate_data import get_car_data
from src.generate_data import get_fuel_data



def test_car_data_columns(monkeypatch):
    """
    test to check if get_car_data() function
    return DataFrame with expected columns.
    :return:
    """
    fake_df = pd.DataFrame({
        "model": ["Civic", "Corolla"],
        "brand": ["Honda", "Toyota"],
        "year": [2010, 2015],
        "price": [15000, 12000],
        "extra_col": ["extra", "extra"]
    })

    monkeypatch.setattr(pd, "read_csv", lambda *args, **kwargs: fake_df)

    df = get_car_data()
    assert list(df.columns) == ["model", "brand", "year", "price"]


def test_fuel_data_columns(monkeypatch):
    """
    test to check if get_fuel_data() function
    return DataFrame with expected columns.
    :return:
    """
    fake_df = pd.DataFrame({
        "make": ["Ford", "BMW"],
        "model": ["Focus", "320i"],
        "year": [2012, 2018],
        "combination_mpg": [28, 35],
        "extra": ["extra", "extra"]
    })

    monkeypatch.setattr(pd, "read_csv", lambda *args, **kwargs: fake_df)
    df = get_fuel_data()
    assert list(df.columns) == ["brand", "model", "year", "fuelEfficiency"]





