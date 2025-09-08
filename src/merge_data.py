"""
merge_data.py
-----------------------------------------------
This script merges Cars and Fuel Efficiency DataFrames on 'name' and 'year'.

    Only the 'FuelEfficiency' column from the fuel DataFrame is retained
    to avoid unnecessary columns in the merged result.

    The merged DataFrame is also exported to CSV for downstream tasks
    such as visualization or further analysis.

"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

def merge_dataframes(cars_df, fuel_df) -> pd.DataFrame:

    # selecting only 'name', 'year', and 'FuelEfficiency' from fuel DataFrame
    processed_fuel = fuel_df[['name', 'year', 'fuelEfficiency']]

    merged_df = pd.merge(cars_df,processed_fuel,on = ['name','year'], how='left')

    merged_df = merged_df.drop(columns=['name'])

    merged_df.to_csv(PROCESSED_DIR / "merged_data.csv", index = False)

    return merged_df
