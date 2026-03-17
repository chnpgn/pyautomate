from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_chrome_driver():
    """Initializes a maximized Chrome driver."""
    options = Options()
    options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)


def fill_form(driver, url, form_data, click_submit=True):
    """Navigates to a URL and fills multiple fields based on ID."""
    driver.get(url)
    wait = WebDriverWait(driver, 10)  # Wait up to 10 seconds

    # Iterate through dictionary to fill fields
    for control_id, value in form_data.items():
        try:
            # Wait for each element to be ready before typing
            element = wait.until(EC.presence_of_element_located((By.ID, control_id)))
            element.clear()  # Clear existing text if any
            element.send_keys(value)
        except Exception as e:
            print(f"Could not fill field '{control_id}': {e}")
            raise

    # Handle submission
    if click_submit:
        submit_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        submit_button.click()
    else:
        # Submit by pressing Enter on the last element handled
        element.send_keys(Keys.RETURN)

    print("Form interaction complete.")


def main():
    """The main function"""
    # Use snake_case for local configuration variables
    target_url = "https://example.com/form.html"
    user_data = {
        "tbFirstName": "John",
        "tbLastName": "Doe",
        "tbUserName": "johndoe123",
        "tbCellPhone": "123-456-7890",
    }

    driver = get_chrome_driver()

    try:
        fill_form(driver, target_url, user_data, click_submit=False)
    except Exception as err:
        print(f"Application Error: {err}")
    finally:
        # Keep cleanup logic in the main entry point
        print("\nProcess finished.")
        input("Press Enter to close the browser...")
        driver.quit()


if __name__ == "__main__":
    main()
