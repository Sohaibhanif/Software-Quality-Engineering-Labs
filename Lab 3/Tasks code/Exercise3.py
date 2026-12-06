from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

wait = WebDriverWait(driver, 10)

first_name = wait.until(
    EC.visibility_of_element_located((By.ID, "firstName"))
)
first_name.send_keys("Usman")

last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Sheikh")

email = driver.find_element(By.ID, "userEmail")
email.send_keys("usmansheikhusman321@gmail.com")

gender = driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-1']"
)
gender.click()

mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03164904926")

print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender Selected:",
      driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile Number:", mobile.get_attribute("value"))
time.sleep(5)

driver.quit()
