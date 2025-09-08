-- SQL query to merge Cars and FuelEfficiency tables from TDB database.
SELECT
    c.Brand,
    c.Model,
    c.Year,
    c.Price,
    f.FuelEfficiency
FROM
    Cars c
LEFT JOIN
    Fuel_Efficiency_per_car f
ON
    c.Model = f.Model;
