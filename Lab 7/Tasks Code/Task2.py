from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

time.sleep(2)

email_field = driver.find_element(By.ID, "userEmail")

invalid_emails = [
    "notanemail",
    "missing@",
    "@nodomain.com",
    "user@.com"
]

for email in invalid_emails:
    email_field.clear()
    email_field.send_keys(email)

    validation_msg = email_field.get_attribute("validationMessage")

    print("Email:", email)
    print("Validation Message:", validation_msg)
    print("-------------------------")

email_field.clear()
email_field.send_keys("test@example.com")

print("Valid Email:", email_field.get_attribute("value"))
print("Validation Message:", email_field.get_attribute("validationMessage"))

time.sleep(2)

driver.quit()