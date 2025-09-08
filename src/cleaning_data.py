"""
cleaning_data.py
----------------------------------------------------
Handles cleaning and preprocessing of raw data before merging.

Data Cleaning Steps:
    1. Remove duplicates
    2. Handle missing values
    3. Standardize column names: combine brand and model into a single 'name' column for easier matching.
    4. def clean_name_column(df, column='name') :
        Standardize the 'name' column:
           - Convert to lowercase
           - Strip trailing whitespace
           - Remove special characters (keep only letters, numbers, and spaces)
           - Remove all spaces from the 'name' column to avoid mismatches due to extra or missing spaces.
    5. Save cleaned dataframes to data/processed/

"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEANED_DIR = BASE_DIR / "data" / "cleaned"


def cleaned_cars_df(df_cars) -> pd.DataFrame:
    df_cars = df_cars.copy()
    #drop duplicates
    df_cars = df_cars.drop_duplicates()
    #drop rows if price, name , brand are missing
    df_cars.dropna(subset=['brand','model','price'], inplace=True)
    #'name' column
    df_cars["name"] = df_cars["brand"] + "" + df_cars["model"]

    df_cars = clean_name_column(df_cars)

    df_cars.to_csv(CLEANED_DIR / "cleaned_cars_dataset.csv")

    return df_cars



def cleaned_fuel_df(df_fuel)-> pd.DataFrame:
    df_fuel = df_fuel.copy()
    # drop duplicates
    df_fuel = df_fuel.drop_duplicates()
    # drop rows if make, name, combination_mpg are missing
    df_fuel.dropna(subset=['brand', 'model', 'fuelEfficiency'], inplace=True)
    # 'name' column
    df_fuel["name"] = df_fuel["brand"] + "" + df_fuel["model"]

    df_fuel = clean_name_column(df_fuel)

    df_fuel.to_csv(CLEANED_DIR / "cleaned_mpg_dataset.csv")

    return df_fuel



def clean_name_column(df, column='name') -> pd.DataFrame:
    """
        df (pd.DataFrame): Input DataFrame
        column (str): Column name to clean (default 'name')

    Returns:
        pd.DataFrame: DataFrame with cleaned column
    """
    df = df.copy()
    # 'name' column to lowercase
    df[column] = df[column].str.lower()
    # strip whitespaces in 'name' column
    df[column] = df[column].str.strip()
    # remove special characters in 'name' column
    df[column] = df[column].str.replace(r"[^a-zA-Z0-9 ]", "", regex=True)
    # remove all spaces from the 'name' column
    df[column] = df[column].str.replace(" ", "", regex=False)

    return df












