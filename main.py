"""
main.py
-----------------------------------------------
This script orchestrates the workflow: data loading, preprocessing, merging,
and exporting the final dataset for further analysis or visualization.

    Workflow Steps:
    1. Load raw data from source CSVs or other sources using generate_data.py
    2. Clean and preprocess the Cars and Fuel datasets using cleaning_data.py
    3. Merge and export the cleaned datasets using merge_data.py
"""

from src.generate_data import get_car_data, get_fuel_data
from src.cleaning_data import cleaned_cars_df, cleaned_fuel_df
from src.merge_data import merge_dataframes

def main():

    # load data from raw datasets
    cars_df = get_car_data()
    fuel_df = get_fuel_data()

    # clean data
    cleaned_car_data = cleaned_cars_df(cars_df)
    cleaned_fuel_data = cleaned_fuel_df(fuel_df)

    # merge data
    merged_data = merge_dataframes(cleaned_car_data, cleaned_fuel_data)
    print(merged_data)

if __name__ == "__main__":
    main()




