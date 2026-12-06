import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/alerts"
STUDENT_NAME = "Usman"


def run_1c_prompt_dialog(name: str) -> None:
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "none"
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.get(URL)
        button = WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.ID, "promtButton"))
        )
        button.click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        prompt = driver.switch_to.alert
        print("1c - Prompt Dialog Text:", prompt.text)
        prompt.send_keys(name)
        prompt.accept()
        response_text = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "promptResult"))
        ).text
        print("Prompt Response:", response_text)
        assert name in response_text, f"Expected '{name}' to appear in '{response_text}'"
        print(f"Verified: '{name}' is in the prompt response.")
    finally:
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    run_1c_prompt_dialog(STUDENT_NAME)