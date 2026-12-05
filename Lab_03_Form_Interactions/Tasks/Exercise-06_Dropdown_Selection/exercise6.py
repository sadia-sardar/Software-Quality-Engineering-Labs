
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")
time.sleep(3)

# Switch to iframe
driver.switch_to.frame("iframeResult")

# Find dropdown
dropdown_element = driver.find_element(By.TAG_NAME, "select")
dropdown = Select(dropdown_element)

# Select by visible text
dropdown.select_by_visible_text("Saab")
print("Selected by Text:", dropdown.first_selected_option.text)

# Select by index
dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

# Select by value
dropdown.select_by_value("audi")
print("Selected by Value:", dropdown.first_selected_option.text)

time.sleep(3)
driver.quit()
