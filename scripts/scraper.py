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


# ==========================
# Driver Setup
# ==========================

def setup_driver():
    """
    Create and return Chrome WebDriver.
    """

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

def open_website(driver):

    url = "https://www.zomato.com/ncr/delivery-in-noida"

    driver.get(url)
    driver.save_screenshot("images/zomato_page.png")
    print("Screenshot Saved")

def get_restaurant_cards(driver):
    """
    Find all restaurant cards on the page.
    """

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

def extract_restaurant_names(cards):
    """
    Extract restaurant names from restaurant cards.
    """

    restaurant_names = []

    for card in cards:

        try:
            name = card.find_element(By.TAG_NAME, "h4").text

            restaurant_names.append(name)

        except Exception:
            continue

    return restaurant_names

# ==========================
# Main Function
# ==========================

def main():

    driver = setup_driver()

    open_website(driver)

    print("Current URL :", driver.current_url)
    print("Page Title  :", driver.title)

    cards = get_restaurant_cards(driver)

    print(f"\nRestaurant Cards Found : {len(cards)}")

    restaurant_names = extract_restaurant_names(cards)

    print("\nRestaurant Names:\n")

    for name in restaurant_names:
        print(name)

    input("\nPress Enter to close browser...")

    driver.quit()


if __name__ == "__main__":
    main()