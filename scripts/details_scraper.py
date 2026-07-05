"""
Project : Restaurant Analytics Dashboard
Author  : Aamir

Purpose :
Scrape restaurant details from restaurant_links.csv
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from progress import save_progress, load_progress
import pandas as pd
from tqdm import tqdm

from logger import logger
from config import *

from parser import (
    get_soup,
    extract_restaurant_name,
    extract_rating,
    extract_address,
)

def setup_driver():
    """
    Create Chrome Driver.
    """

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    return driver


def load_links():
    """
    Load restaurant links CSV.
    """

    logger.info("Loading restaurant links...")

    df = pd.read_csv(
        RAW_DATA_DIR / "restaurant_links.csv"
    )

    logger.info(
        f"Restaurants Loaded : {len(df)}"
    )

    return df

from selenium.common.exceptions import (
    TimeoutException,
    InvalidSessionIdException,
    WebDriverException
)

# ==================================================
# VISIT RESTAURANT
# ==================================================

def visit_restaurant(driver, link):
    """
    Open restaurant page.
    Returns:
        success (bool)
        driver (webdriver)
    """

    try:

        logger.info(f"Opening : {link}")

        driver.get(link)

        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "h1")
            )
        )

        return True, driver

    except TimeoutException:

        logger.warning(f"Timeout : {link}")

        return False, driver

    except InvalidSessionIdException:

        logger.warning("Chrome session lost.")

        try:
            driver.quit()
        except:
            pass

        driver = setup_driver()

        return False, driver

    except WebDriverException as e:

        logger.warning(f"WebDriver Error : {e}")

        try:
            driver.quit()
        except:
            pass

        driver = setup_driver()

        return False, driver

    except Exception as e:

        logger.error(f"Failed : {link}")
        logger.error(e)

        return False, driver
    

# ==================================================
# EXTRACT DETAILS
# ==================================================

def extract_details(driver, city, link):
    """
    Extract restaurant details from current page.
    """

    soup = get_soup(driver.page_source)

    data = {

        "Restaurant": extract_restaurant_name(soup),

        "Rating": extract_rating(driver),

        "Address": extract_address(driver),

        "City": city,

        "Link": link

    }

    return data



# ==========================
# Save Batch
# ==========================

def save_batch(data, batch_no):
    """
    Save current batch to CSV.
    """

    df = pd.DataFrame(data)

    file_path = RAW_DATA_DIR / f"restaurants_batch_{batch_no}.csv"

    df.to_csv(
        file_path,
        index=False,
        encoding="utf-8-sig"
    )

    logger.info(f"Batch {batch_no} Saved")


def main():

    driver = setup_driver()

    # Load restaurant links
    df = load_links()

    # Resume from last progress
    start_index = load_progress()

    logger.info(f"Starting From Index : {start_index}")

    batch = []

    batch_size = 100        # Production ke liye (testing ke liye 20 rakh sakte ho)

    # Batch number
    batch_no = (start_index // batch_size) + 1

    # Resume loop
    for index, row in tqdm(
        df.iloc[start_index:].iterrows(),
        total=len(df) - start_index
    ):

        # Open restaurant page
        success, driver = visit_restaurant(
            driver,
            row["Link"]
        )

        if not success:
            continue

        # Extract details
        details = extract_details(
            driver,
            row["City"],
            row["Link"]
        )

        print(details)

        batch.append(details)

        # Save progress
        save_progress(index + 1)

        # Every batch save + restart browser
        if len(batch) >= batch_size:

            save_batch(
                batch,
                batch_no
            )

            logger.info(f"Batch {batch_no} Saved")

            batch = []

            batch_no += 1

            # Restart browser to avoid memory leak
            try:
                driver.quit()
            except:
                pass

            driver = setup_driver()

    # Save remaining restaurants
    if batch:

        save_batch(
            batch,
            batch_no
        )

        logger.info(f"Final Batch {batch_no} Saved")

    logger.info("Scraping Completed Successfully.")

    try:
        driver.quit()
    except:
        pass


if __name__ == "__main__":
    main()