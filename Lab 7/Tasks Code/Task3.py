from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

time.sleep(2)

phone_field = driver.find_element(By.ID, "userNumber")

test_numbers = [
    "abcdefghij",
    "12345abcde",
    "1234567890",
    "12345"
]

for number in test_numbers:
    phone_field.clear()
    phone_field.send_keys(number)

    entered_value = phone_field.get_attribute("value")

    print("Input:", number)
    print("Accepted Value:", entered_value)
    print("-------------------------")

time.sleep(2)

driver.quit()