from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 20)

driver.get("https://the-internet.herokuapp.com/dropdown")

dropdown = wait.until(
    EC.presence_of_element_located((By.ID, "dropdown"))
)

select = Select(dropdown)

select.select_by_visible_text("Option 1")
print("Selected by Visible Text:", select.first_selected_option.text)

time.sleep(2)

select.select_by_index(2)
print("Selected by Index:", select.first_selected_option.text)

time.sleep(2)

select.select_by_value("1")
print("Selected by Value:", select.first_selected_option.text)

time.sleep(3)

driver.quit()
 
