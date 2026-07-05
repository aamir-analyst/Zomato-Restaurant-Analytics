"""
Project : Restaurant Analytics Dashboard
Author  : Aamir

Purpose :
Clean scraped restaurant dataset.
"""

import pandas as pd

from logger import logger
from config import *


# ==================================================
# LOAD DATA
# ==================================================

def load_data():

    logger.info("Loading restaurants_raw.csv")

    df = pd.read_csv(RAW_DATA_FILE)

    logger.info(f"Records Loaded : {len(df)}")

    return df


# ==================================================
# CLEAN DATA
# ==================================================

def clean_data(df):

    logger.info("Cleaning Data...")

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Remove duplicate links
    df.drop_duplicates(
        subset=["Link"],
        inplace=True
    )

    # Remove empty restaurant names
    df = df[df["Restaurant"].notna()]

    # Replace N/A with NA
    df.replace(
        "N/A",
        pd.NA,
        inplace=True
    )

    # Rating → Numeric
    df["Rating"] = pd.to_numeric(
        df["Rating"],
        errors="coerce"
    )

    # Remove rows without rating
    df.dropna(
        subset=["Rating"],
        inplace=True
    )

    # Remove extra spaces
    df["Restaurant"] = (
        df["Restaurant"]
        .astype(str)
        .str.strip()
    )

    df["Address"] = (
        df["Address"]
        .astype(str)
        .str.strip()
    )

    df["City"] = (
        df["City"]
        .astype(str)
        .str.title()
    )

    df.reset_index(
        drop=True,
        inplace=True
    )

    logger.info(
        f"Final Records : {len(df)}"
    )

    return df


# ==================================================
# SAVE DATA
# ==================================================

def save_data(df):

    output_file = CLEANED_DATA_DIR / "restaurants_cleaned_v2.csv"

    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8"
    )

    logger.info(
        f"{output_file.name} Saved"
    )
# ==================================================
# MAIN
# ==================================================

def main():

    df = load_data()

    df = clean_data(df)

    save_data(df)


if __name__ == "__main__":
    main()