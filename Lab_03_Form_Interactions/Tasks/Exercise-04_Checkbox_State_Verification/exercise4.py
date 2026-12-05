
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

# Find both checkboxes
checkbox1 = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]")

# Check initial state
print("Initial State:", checkbox1.is_selected())

# Click checkbox
checkbox1.click()
print("After First Click:", checkbox1.is_selected())

# Click again
checkbox1.click()
print("After Second Click:", checkbox1.is_selected())

time.sleep(3)
driver.quit()
