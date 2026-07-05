"""
Project : Restaurant Analytics Dashboard
Author  : Aamir
Purpose : Scrape restaurant data using Selenium
"""

# ==========================
# Imports
# ==========================

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
from tqdm import tqdm
import time

from logger import logger
from config import *
from parser import (
    get_soup,
    extract_restaurant_name,
    extract_rating,
    extract_address,
)

# ==========================
# Driver Setup
# ==========================

def setup_driver():
    """Create and return Chrome WebDriver."""

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    return driver


# ==========================
# Open Website
# ==========================

def open_website(driver, location):
    """
    Open Zomato delivery page for a given location.
    """

    try:

        url = f"{BASE_URL}/delivery-in-{location}"

        logger.info(f"Opening URL : {url}")

        driver.get(url)

        # Wait until page is fully loaded
        WebDriverWait(driver, 20).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

        # Save Screenshot
        screenshot_path = IMAGES_DIR / f"{location}.png"

        driver.save_screenshot(str(screenshot_path))

        logger.info(f"{location.upper()} page opened successfully.")

    except Exception as e:

        logger.error(f"Failed to open {location} page.")

        logger.error(e)
# ==========================
# Find Restaurant Cards
# ==========================

def get_restaurant_cards(driver):
    """Find all restaurant cards."""

    wait = WebDriverWait(driver, 20)

    cards = wait.until(
        EC.presence_of_all_elements_located(
            (
                By.XPATH,
                "//a[contains(@href,'/order')]"
            )
        )
    )

    return cards


# ==========================
# Extract Restaurant Name & Link
# ==========================

def extract_restaurant_data(cards):
    """Extract restaurant names and links."""

    restaurants = []

    seen_links = set()

    for card in cards:

        try:

            try:
                name = card.find_element(By.TAG_NAME, "h4").text
            except:
                continue

            link = card.get_attribute("href")

            if not link:
                continue

            if link in seen_links:
                continue

            seen_links.add(link)

            restaurants.append(
                {
                    "Restaurant": name,
                    "Link": link
                }
            )

        except Exception:
            continue

    return restaurants


# ==========================
# Safe Text Function
# ==========================

def safe_get_text(driver, xpath):
    """Safely get text using XPath."""

    try:
        return driver.find_element(By.XPATH, xpath).text.strip()

    except:
        return "N/A"







def scroll_page(driver, scrolls=10):
    """
    Scroll page to load more restaurants.
    """

    for i in range(scrolls):

        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        logger.info(f"Scrolling... {i+1}/{scrolls}")

        time.sleep(4)   
# ==========================
# Visit Restaurant Pages
# ==========================

def visit_restaurant_pages(driver, restaurants):
    """
    Visit every restaurant page and extract details.
    """

    from bs4 import BeautifulSoup

    all_restaurants = []

    for restaurant in tqdm(restaurants):

        try:

            driver.get(restaurant["Link"])

            wait = WebDriverWait(driver, 15)

            wait.until(
                EC.presence_of_element_located(
                    (
                        By.TAG_NAME,
                        "h1"
                    )
                )
            )

            logger.info(f"Opening : {restaurant['Restaurant']}")

            # ==========================
            # Parse HTML using BeautifulSoup
            # ==========================

            soup = get_soup(driver.page_source)

            # Restaurant Name
            restaurant_name = extract_restaurant_name(soup)
            # Rating (fallback to Selenium XPath if needed)
            rating = extract_rating(driver)

            # Address
            address = extract_address(driver)

            data = {

                "Restaurant": restaurant_name,
                "Rating": rating,
                "Address": address,
                "Link": restaurant["Link"]

            }

            all_restaurants.append(data)

        except Exception as e:

            logger.error(e)

    return all_restaurants
# ==========================
# Main Function
# ==========================

def main():

    driver = setup_driver()

    all_restaurants = []

    for location in LOCATIONS:

        logger.info("=" * 60)
        logger.info(f"Scraping Location : {location.upper()}")

        # Open Website
        open_website(driver, location)

        # Scroll Page
        scroll_page(driver, scrolls=10)

        print("\nCurrent URL :", driver.current_url)
        print("Page Title  :", driver.title)

        # Get Restaurant Cards
        cards = get_restaurant_cards(driver)

        print(f"\nRestaurant Cards Found : {len(cards)}")

        # Extract Restaurant Name & Link
        restaurants = extract_restaurant_data(cards)

        # Visit Restaurant Pages
        restaurant_details = visit_restaurant_pages(
            driver,
            restaurants
        )

        # Store all restaurants
        all_restaurants.extend(restaurant_details)

    print("\nTotal Restaurants Scraped :", len(all_restaurants))

    # Create DataFrame
    df = pd.DataFrame(all_restaurants)

    # Remove duplicate restaurants
    df.drop_duplicates(
        subset=["Link"],
        inplace=True
    )

    df.reset_index(
        drop=True,
        inplace=True
    )

    # Save CSV
    df.to_csv(
        RAW_DATA_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    logger.info("CSV Saved Successfully")

    print(df.head())

    input("\nPress ENTER to close browser...")

    driver.quit()


# ==========================
# Run Program
# ==========================

if __name__ == "__main__":
    main()