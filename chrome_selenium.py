from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# 1. Configure Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

# 2. Setup Chrome (Modern Selenium handles the Service/Driver automatically)
# This removes the dependency on webdriver_manager entirely
driver = webdriver.Chrome(options=chrome_options)

try:
    # 3. Open Google
    driver.get("https://www.google.com")
    print(f"Success! Opened: {driver.title}")

    # Keep browser open until user input
    input("Press Enter to close the browser...")

finally:
    # 4. Quit browser
    driver.quit()
