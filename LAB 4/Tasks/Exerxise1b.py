import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/alerts"


def run_1b_confirm_dialog() -> None:
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "none"
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.get(URL)
        button = WebDriverWait(driver, 45).until(
            EC.element_to_be_clickable((By.ID, "confirmButton"))
        )
        button.click()
        WebDriverWait(driver, 20).until(EC.alert_is_present())
        confirm = driver.switch_to.alert
        print("Confirm Dialog Text:", confirm.text)
        confirm.dismiss()
        result_text = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.ID, "confirmResult"))
        ).text
        print("Confirm Result:", result_text)
    finally:
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    run_1b_confirm_dialog()