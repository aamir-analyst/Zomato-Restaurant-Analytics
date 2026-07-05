"""
Project : Restaurant Analytics Dashboard
Author  : Aamir
Purpose : Run complete pipeline
"""

from logger import logger

from links_scraper import main as links_main
from details_scraper import main as details_main
from cleaning import main as cleaning_main


def main():

    logger.info("=" * 60)
    logger.info("Restaurant Analytics Pipeline Started")
    logger.info("=" * 60)

    # Step 1
    logger.info("Step 1 : Collecting Restaurant Links")
    links_main()

    # Step 2
    logger.info("Step 2 : Scraping Restaurant Details")
    details_main()

    # Step 3
    logger.info("Step 3 : Cleaning Dataset")
    cleaning_main()

    logger.info("=" * 60)
    logger.info("Pipeline Completed Successfully")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()