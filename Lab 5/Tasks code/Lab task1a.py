from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    enable_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_btn.click()
    print("Clicked 'enableAfter' button. Text:", enable_btn.text)

    color_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Found 'colorChange' button. Text:", color_btn.text, "| Class:", color_btn.get_attribute("class"))

    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    visible_btn.click()
    print("Clicked 'visibleAfter' button. Text:", visible_btn.text)

finally:
    driver.quit()