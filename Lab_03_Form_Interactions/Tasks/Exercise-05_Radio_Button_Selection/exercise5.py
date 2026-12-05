
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/radio-button")
time.sleep(2)

# Select Yes radio button
yes_radio = driver.find_element(By.ID, "yesRadio")
driver.find_element(By.CSS_SELECTOR, "label[for='yesRadio']").click()

print("Yes Selected:", yes_radio.is_selected())

# Select Impressive radio button
impressive_radio = driver.find_element(By.ID, "impressiveRadio")
driver.find_element(By.CSS_SELECTOR, "label[for='impressiveRadio']").click()

print("Impressive Selected:", impressive_radio.is_selected())
print("Yes Selected After Second Click:", yes_radio.is_selected())

time.sleep(3)
driver.quit()
