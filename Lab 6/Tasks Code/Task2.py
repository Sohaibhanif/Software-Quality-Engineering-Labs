from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import os

driver = webdriver.Chrome()
driver.maximize_window()

folder = r"C:\Users\usman\OneDrive\Pictures\Screenshots"
os.makedirs(folder, exist_ok=True)

try:
    driver.get("https://github.com")

    # Wait for page loading
    WebDriverWait(driver, 30).until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    # Locate GitHub header
    header = WebDriverWait(driver, 20).until(
        lambda d: d.find_element(By.TAG_NAME, "header")
    )

    # Capture only header
    header.screenshot(
        os.path.join(folder, "github_header.png")
    )

    print("Header screenshot saved successfully!")

finally:
    driver.quit()
