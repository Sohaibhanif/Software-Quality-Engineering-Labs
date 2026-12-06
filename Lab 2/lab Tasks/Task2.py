from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

driver.find_element(By.ID, "username")
print("Username field located using ID")

driver.find_element(By.NAME, "username")
print("Username field located using NAME")

driver.find_element(By.XPATH, "//input[@id='username']")
print("Username field located using XPATH")

driver.quit()