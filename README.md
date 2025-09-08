# Data Analysis on Cars
This project analyzes car datasets to study price trends, brand comparisons and fuel efficieny.

## Data Sources
- `cars_dataset.csv` : This dataset consists of 2000 synthetic entries representing used car listings. Each entry includes key attributes that influence vehicle pricing, such as brand, model, year, engine size, mileage, fuel type, transmission, car type, drive type, and the corresponding estimated market price.<br>
Source : [Kaggle - Cars Dataset](https://www.kaggle.com/datasets/abdulwadood11220/car-dataset-for-price-prediction-2000-rows?resource=download)  
- `car_mpg.csv` : This dataset contains information about 550 car models, focusing on essential performance metrics and specifications. It is particularly useful for analyzing fuel efficiency, engine configurations, and vehicle classifications across different manufacturers and years. <br>
Source : [Kaggle - Cars Fuel Efficieny Dataset](https://www.kaggle.com/datasets/arslaan5/explore-car-performance-fuel-efficiency-data)


## Project Structure
```
Cars/
│── README.md                       # Documentation 
│── requirements.txt                # Python dependencies
│── data/
│   ├── raw/                        # Raw datasets (cars_dataset.csv, car_mpg.csv ; unmodified)
│   ├── cleaned/                    # Cleaned and transformed datasets for specific purposes
│   └── processed/                  # Cleaned and merged dataset, exported for Tableau
│
│── src/                            # Python scripts 
│   ├── generate_data.py            # Generates dataframes
│   ├── cleaning_data.py            # preprocessing data 
│   ├── merge_data.py               # Merge/join 
│
│── main.py                         # overall workflow
│
│── visualizations/                 # Tableau workbook/packaged files (.twbx)
│   ├── scatter_plot.twbx 
│   ├── scorecards.twbx 
│   └── dashboard.twbx
│
│── merge_query.sql       #sql query file
│  
│── tests/                          # Unit tests for functions                
│   ├── test_generate_data.py           
│   ├── test_clean_data.py            
│   ├── test_merge_data.py               
└──      
```


## Installation & Setup
1. Install dependencies <br>
Run the following command to install all required Python packages <br>
``` pip install -r requirements.txt  ``` 
2. Run the project <br>
Execute the main script to start the data processing pipeline: <br>
``` python main.py ```


## Notes on Data Preprocessing
- Fuel Efficiency per car with columns: 'model','brand','year', "Fuel Efficiency" for an efficient merge later on.
- A standard column was created for the merge: combining brand and model into a single `name` column for easier matching.
- The merge is performed on both `name` and `year` to ensure accuracy. 
This prevents mismatches where the same car model appears across multiple 
years with different fuel efficiency values. 
Without 'year', merging only on 'name' could lead to incorrect or duplicated data.
- The project is structured to isolate the data source logic inside 
`generate_data.py`. This design choice ensures that if the underlying 
data source changes, only `generate_data.py` needs to be updated.


## Visualization & Dashboard

- To access the Tableau dashboard in `visualizations folder`: open the Tableau dashboard (.twbx file) in Tableau Desktop or Tableau Public.
<br>
1. Scatter Plot: Car Price vs Year shows the relationship between the year of cars and their market price.
2. Scorecards: Average Price by Brand.
- following is the image of the resulting Dashboard <br>
![Car Dashboard](visualizations/dashboard.png)
