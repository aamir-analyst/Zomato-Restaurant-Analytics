from bs4 import BeautifulSoup


def get_soup(page_source):
    """
    Create BeautifulSoup object.
    """
    return BeautifulSoup(page_source, "lxml")


# ==========================
# Restaurant Name
# ==========================

def extract_restaurant_name(soup):

    try:
        return soup.find("h1").get_text(strip=True)

    except:
        return "N/A"


# ==========================
# Rating
# ==========================

def extract_rating(driver):

    try:
        return driver.find_element(
            "xpath",
            '//*[@id="root"]/div/main/div/section[2]/section/section/div/div/div/section/div[3]/div/div[1]/div/div/div[1]'
        ).text.strip()

    except:
        return "N/A"


# ==========================
# Address
# ==========================

def extract_address(driver):

    try:
        return driver.find_element(
            "xpath",
            '//*[@id="root"]/div/main/div/section[2]/section/section/div/div/section[1]/div[2]'
        ).text.strip()

    except:
        return "N/A"