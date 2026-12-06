from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")
time.sleep(5)

links = driver.find_elements(By.TAG_NAME, "a")

print("Total number of links:", len(links))

driver.quit()