from selenium import webdriver
from selenium.webdriver.edge.options import Options

# 1. Configure Edge options
edge_options = Options()
edge_options.add_argument("--start-maximized")

# 2. Simplified Setup
# Modern Selenium automatically finds the driver and browser for you.
# You don't need EdgeChromiumDriverManager().install() anymore.
driver = webdriver.Edge(options=edge_options)

try:
    # 3. Open Google
    driver.get("https://www.google.com")
    print("Page title is:", driver.title)

    # Keep browser open until user input
    input("Press Enter to close the browser...")

finally:
    # 4. Quit browser safely
    driver.quit()
