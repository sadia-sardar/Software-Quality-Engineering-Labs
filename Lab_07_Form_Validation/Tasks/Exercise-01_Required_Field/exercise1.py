
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

wait = WebDriverWait(driver, 15)

time.sleep(3)

# Scroll to Submit button
submit_button = wait.until(
    EC.presence_of_element_located((By.ID, "submit"))
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    submit_button
)

time.sleep(2)

# Click using JavaScript
driver.execute_script("arguments[0].click();", submit_button)

time.sleep(3)

print("Exercise 1: Required Field Validation")
print("Submit button clicked without entering data.")
print("Required field validation test completed.")

time.sleep(30)

driver.quit()
