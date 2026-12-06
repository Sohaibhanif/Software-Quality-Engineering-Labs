import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/alerts"


def run_1a_simple_alert() -> None:
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "none"
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.get(URL)
        button = WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.ID, "alertButton"))
        )
        button.click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        print("Simple Alert Text:", alert.text)
        alert.accept()
        print("Simple Alert accepted.")
    finally:
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    run_1a_simple_alert()
