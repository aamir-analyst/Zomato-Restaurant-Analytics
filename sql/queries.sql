-- Create Database
CREATE DATABASE analytics;

USE analytics;

-- Create Table
CREATE TABLE zomato (
    Restaurant TEXT,
    Rating DOUBLE,
    Address TEXT,
    City TEXT,
    Link TEXT
);

-- Total Restaurants
SELECT COUNT(*) AS Total_Restaurants
FROM zomato;

-- Restaurants by City
SELECT City, COUNT(*) AS Total_Restaurants
FROM zomato
GROUP BY City
ORDER BY Total_Restaurants DESC;

-- Average Rating by City
SELECT City,
       ROUND(AVG(Rating),2) AS Average_Rating
FROM zomato
GROUP BY City
ORDER BY Average_Rating DESC;

-- Top 10 Restaurants
SELECT Restaurant,
       Rating,
       City
FROM zomato
ORDER BY Rating DESC
LIMIT 10;

-- Rating Distribution
SELECT Rating,
       COUNT(*) AS Restaurants
FROM zomato
GROUP BY Rating
ORDER BY Rating DESC;