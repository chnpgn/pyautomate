"""The main module"""

import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def fill_single_form(driver, url, sample_data, click_submit):
    """Handles the navigation and filling of a single form instance."""
    # 1. Navigate to the form for every entry
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    try:
        # 2. Fill fields dynamically
        for control_id, value in sample_data.items():
            element = wait.until(EC.presence_of_element_located((By.ID, control_id)))
            element.clear()
            element.send_keys(value)

        # 3. Submit logic
        if click_submit:
            # More robust XPATH that looks for text or type
            submit_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[@type='submit'] | //input[@type='submit']")
                )
            )
            submit_btn.click()
        else:
            last_id = list(sample_data.keys())[-1]
            driver.find_element(By.ID, last_id).send_keys(Keys.RETURN)

        print(f"Successfully processed entry for: {list(sample_data.values())[0]}")

    except Exception as e:
        print(f"Error filling form for data {sample_data}: {e}")


def main():
    """The main function"""
    # Use snake_case for local variables
    site_url = "https://your_url_here.com/form.html"
    data_file = "data.json"

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=chrome_options)

    try:
        # Load JSON data
        with open(data_file, "r", encoding="utf-8") as f:
            data_list = json.load(f)

        # Process each record
        for entry in data_list:
            fill_single_form(driver, site_url, entry, click_submit=True)
            # Short aesthetic pause between different form submissions
            time.sleep(1)

    except FileNotFoundError:
        print(f"Critical Error: {data_file} not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        print("\nAll tasks complete.")
        input("Press Enter to close the browser...")
        driver.quit()


if __name__ == "__main__":
    main()
