"""
Project : Restaurant Analytics Dashboard
Author  : Aamir

Purpose:
Merge all restaurant batch files into one CSV.
"""

import pandas as pd
from pathlib import Path

from config import RAW_DATA_DIR
from logger import logger


# ==================================================
# MAIN
# ==================================================

def main():

    logger.info("Searching batch files...")

    batch_files = sorted(
    RAW_DATA_DIR.glob("restaurants_batch_*.csv"),
    key=lambda x: int(x.stem.split("_")[-1])
)

    if not batch_files:

        logger.error("No batch files found.")

        return

    logger.info(f"Batch Files Found : {len(batch_files)}")

    all_data = []

    # Read every batch
    for file in batch_files:

        logger.info(f"Reading : {file.name}")

        df = pd.read_csv(file)

        all_data.append(df)

    # Merge all batches
    final_df = pd.concat(
        all_data,
        ignore_index=True
    )

    logger.info(f"Total Records : {len(final_df)}")

    # Remove duplicate links
    final_df.drop_duplicates(
        subset=["Link"],
        inplace=True
    )

    logger.info(
        f"After Removing Duplicates : {len(final_df)}"
    )

    final_df.reset_index(
        drop=True,
        inplace=True
    )

    # Save final CSV
    output_file = RAW_DATA_DIR / "restaurants_raw.csv"

    final_df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    logger.info("restaurants_raw.csv Saved Successfully")


# ==================================================
# RUN
# ==================================================

if __name__ == "__main__":
    main()