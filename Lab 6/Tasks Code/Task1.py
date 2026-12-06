from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import os

driver = webdriver.Chrome()
driver.maximize_window()

folder = r"C:\Users\usman\OneDrive\Pictures\Screenshots"

# Create folder if it doesn't exist
os.makedirs(folder, exist_ok=True)

websites = {
    "google": "https://www.google.com",
    "wikipedia": "https://www.wikipedia.org",
    "github": "https://github.com"
}

try:
    for name, url in websites.items():

        print("Opening:", name)

        driver.get(url)

        # Wait until page loads
        WebDriverWait(driver, 30).until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Save screenshot
        path = os.path.join(folder, name + ".png")

        driver.save_screenshot(path)

        print("Screenshot saved:", path)

finally:
    driver.quit()

print("All three screenshots completed!")
