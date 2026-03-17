from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_driver(headless=False):
    """Initializes and returns a Chrome WebDriver."""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    if headless:
        chrome_options.add_argument("--headless")

    return webdriver.Chrome(options=chrome_options)


def perform_search(driver, url, search_box_id, search_term, click_submit=False):
    """Navigates to a URL and performs a search operation."""
    driver.get(url)

    # Use Explicit Wait instead of time.sleep
    wait = WebDriverWait(driver, 10)
    search_box = wait.until(EC.presence_of_element_condition((By.ID, search_box_id)))

    search_box.send_keys(search_term)

    if click_submit:
        # Looking for a generic submit button or one related to the form
        submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
    else:
        search_box.send_keys(Keys.RETURN)


def main():
    """The main function"""
    # search_configuration
    search_config = {
        "url": "https://www.wikipedia.org/",
        "search_id": "searchInput",
        "term": "Blue whale",
        "submit": False,
    }

    driver = None

    try:
        print(f"Launching browser to search for: {search_config['term']}...")
        driver = get_driver(headless=False)

        perform_search(
            driver,
            search_config["url"],
            search_config["search_id"],
            search_config["term"],
            search_config["submit"],
        )

        print("Search submitted successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        if driver:
            input("\nPress Enter to close the browser...")
            driver.quit()

if __name__ == "__main__":
    main()
