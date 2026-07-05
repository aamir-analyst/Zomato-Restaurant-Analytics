"""
Project : Restaurant Analytics Dashboard
Author  : Aamir

Purpose :
Collect restaurant links from multiple cities.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

import pandas as pd
import time
import random
from tqdm import tqdm

from logger import logger
from config import *


# ==================================================
# DRIVER
# ==================================================

from selenium.webdriver.chrome.options import Options

def setup_driver():

    options = Options()

    options.add_argument("--start-maximized")

    # Selenium detection kam karne ke liye
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )

    return driver

# ==================================================
# OPEN WEBSITE
# ==================================================

def open_website(driver, location):

    url = f"{BASE_URL}/delivery-in-{location}"

    logger.info(f"Opening : {url}")

    driver.get(url)

    # Wait for page to load
    time.sleep(5)

    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    driver.execute_script("window.scrollTo(0, 0)")


# ==================================================
# SCROLL
# ==================================================





def scroll_page(driver, max_scrolls=100):
    """
    Human-like scrolling to load maximum restaurants.
    """

    actions = ActionChains(driver)

    previous_cards = 0
    same_count = 0

    for i in range(max_scrolls):

        # Random number of PAGE_DOWN presses
        presses = random.randint(2, 4)

        for _ in range(presses):
            actions.send_keys(Keys.PAGE_DOWN).perform()
            time.sleep(random.uniform(0.6, 1.2))

        # Scroll to bottom
        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(random.uniform(2.5, 4.5))

        # Small upward scroll (helps lazy loading)
        driver.execute_script(
            "window.scrollBy(0, -400);"
        )

        time.sleep(1)

        cards = driver.find_elements(
            By.XPATH,
            "//a[contains(@href,'/order')]"
        )

        current_cards = len(cards)

        logger.info(
            f"Scroll {i+1}/{max_scrolls} | Cards : {current_cards}"
        )

        if current_cards == previous_cards:
            same_count += 1
        else:
            same_count = 0

        previous_cards = current_cards

        # Stop only after 8 consecutive scrolls with no change
        if same_count >= 8:
            logger.info("No new restaurants loaded.")
            break

    logger.info(f"Final Cards Found : {previous_cards}")

# ==================================================
# GET CARDS
# ==================================================

def get_cards(driver):

    wait = WebDriverWait(driver, 20)

    cards = wait.until(
        EC.presence_of_all_elements_located(
            (
                By.XPATH,
                "//a[contains(@href,'/order')]"
            )
        )
    )

    unique_cards = []

    seen = set()

    for card in cards:

        try:

            link = card.get_attribute("href")

            if not link:
                continue

            if link in seen:
                continue

            seen.add(link)

            unique_cards.append(card)

        except:
            continue

    logger.info(
        f"Unique Cards : {len(unique_cards)}"
    )

    return unique_cards

# ==================================================
# EXTRACT LINKS
# ==================================================

def extract_links(cards, city):

    restaurants = []

    seen = set()

    for card in cards:

        try:

            link = card.get_attribute("href")

            if not link:
                continue

            if link in seen:
                continue

            seen.add(link)

            # Restaurant name from URL
            slug = link.split("/")[-2]

            # Remove locality from slug
            slug = slug.rsplit("-", 1)[0]

            name = (
                slug
                .replace("-", " ")
                .title()
            )

            restaurants.append(
                {
                    "Restaurant": name,
                    "City": city,
                    "Link": link
                }
            )

        except Exception as e:

            logger.error(e)

    logger.info(
        f"Unique Restaurants : {len(restaurants)}"
    )

    return restaurants
# ==================================================
# SAVE CSV
# ==================================================

def save_links(data):

    df = pd.DataFrame(data)

    df.drop_duplicates(
        subset=["Link"],
        inplace=True
    )

    df.to_csv(
        RAW_DATA_DIR / "restaurant_links.csv",
        index=False,
        encoding="utf-8-sig"
    )

    logger.info("restaurant_links.csv Saved")


# ==================================================
# MAIN
# ==================================================

def main():

    driver = setup_driver()

    all_links = []

    for city in LOCATIONS:

        logger.info("="*60)

        logger.info(city.upper())

        open_website(
            driver,
            city
        )

        scroll_page(driver)

        cards = get_cards(driver)

        logger.info(
            f"Cards Found : {len(cards)}"
        )

        restaurants = extract_links(
            cards,
            city
        )

        logger.info(
            f"Unique Restaurants : {len(restaurants)}"
        )

        all_links.extend(
            restaurants
        )

    save_links(
        all_links
    )

    driver.quit()


if __name__ == "__main__":
    main()