"""
generate_data.py
-----------------------------------------------
This script generates two DataFrames using only selected columns from the original datasets stored in 'data/raw/'

    1. get_car_data() : generates dataframe from cars_dataset.csv with columns: 'model', 'brand', 'year', 'price'

    2. get_fuel_data() : generates dataframe from car_mpg.csv with columns: 'make', 'model', 'year','combination_mpg'

"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def get_car_data():
    df_cars = pd.read_csv(DATA_DIR / "cars_dataset.csv")
    cars = df_cars.loc[:,['model','brand','year','price']]
    return cars


def get_fuel_data():
    df_fuel = pd.read_csv(DATA_DIR / "car_mpg.csv")
    fuel_efficiency_df = df_fuel.loc[:,['make', 'model','year','combination_mpg']]
    # Rename columns
    fuel_efficiency_df.rename(columns={
        'make': 'brand',
        'combination_mpg': 'fuelEfficiency'
    }, inplace=True)
    return fuel_efficiency_df



