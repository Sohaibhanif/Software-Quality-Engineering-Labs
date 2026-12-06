from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 20)

driver.get("https://demoqa.com/automation-practice-form")

male_label = wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, "label[for='gender-radio-1']")
    )
)

female_label = driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-2']"
)

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    male_label
)

time.sleep(2)

male_label.click()

wait.until(lambda d: male.is_selected())

print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())
print("Other Selected:", other.is_selected())

time.sleep(5)

female_label.click()

wait.until(lambda d: female.is_selected())

print("\nAfter Selecting Female:")
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())
print("Other Selected:", other.is_selected())


driver.quit()

