from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/checkboxes")

wait = WebDriverWait(driver, 60)

checkboxes = wait.until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "input[type='checkbox']")
    )
)

checkbox = checkboxes[0]

initial_state = checkbox.is_selected()
print("Initial Checkbox State:", initial_state)

checkbox.click()

first_state = checkbox.is_selected()
print("After First Click:", first_state)

checkbox.click()

second_state = checkbox.is_selected()
print("After Second Click:", second_state)

time.sleep(5)
driver.quit()

