from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

time.sleep(2)

submit_btn = driver.find_element(By.ID, "submit")

driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)

time.sleep(1)

submit_btn.click()

time.sleep(2)

first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

print("First Name Required:", first_name.get_attribute("required"))
print("Last Name Required:", last_name.get_attribute("required"))
print("Email Required:", email.get_attribute("required"))
print("Mobile Required:", mobile.get_attribute("required"))

print("First Name Border Color:", first_name.value_of_css_property("border-color"))

time.sleep(5)
driver.quit()