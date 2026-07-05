"""
Project : Restaurant Analytics Dashboard
Author  : Aamir

Purpose :
Perform Exploratory Data Analysis (EDA)
"""

import pandas as pd

from logger import logger
from config import *

# ==================================================
# LOAD DATA
# ==================================================

def load_data():

    logger.info("Loading cleaned dataset...")

    df = pd.read_csv(CLEANED_DATA_FILE)

    logger.info(f"Records : {len(df)}")

    return df


# ==================================================
# DATASET SUMMARY
# ==================================================

def dataset_summary(df):

    print("\n========== DATASET SUMMARY ==========\n")

    print(f"Total Restaurants : {len(df)}")
    print(f"Total Cities      : {df['City'].nunique()}")
    print(f"Average Rating    : {df['Rating'].mean():.2f}")
    print(f"Highest Rating    : {df['Rating'].max()}")
    print(f"Lowest Rating     : {df['Rating'].min()}")


# ==================================================
# MISSING VALUES
# ==================================================

def missing_values(df):

    print("\n========== MISSING VALUES ==========\n")

    print(df.isnull().sum())


# ==================================================
# RESTAURANTS BY CITY
# ==================================================

def restaurants_by_city(df):

    city_summary = (
        df["City"]
        .value_counts()
        .reset_index()
    )

    city_summary.columns = [
        "City",
        "Restaurants"
    ]

    print("\n========== RESTAURANTS BY CITY ==========\n")

    print(city_summary)

    city_summary.to_csv(
        REPORTS_DIR / "city_summary.csv",
        index=False
    )


# ==================================================
# TOP 10 RESTAURANTS
# ==================================================

def top_restaurants(df):

    top10 = df.sort_values(
        by="Rating",
        ascending=False
    ).head(10)

    print("\n========== TOP 10 RESTAURANTS ==========\n")

    print(
        top10[
            [
                "Restaurant",
                "Rating",
                "City"
            ]
        ]
    )

    top10.to_csv(
        REPORTS_DIR / "top_restaurants.csv",
        index=False
    )


# ==================================================
# MAIN
# ==================================================

def main():

    df = load_data()

    dataset_summary(df)

    missing_values(df)

    restaurants_by_city(df)

    top_restaurants(df)


if __name__ == "__main__":
    main()