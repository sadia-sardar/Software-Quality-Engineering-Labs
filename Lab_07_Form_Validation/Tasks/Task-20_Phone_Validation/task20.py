
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(3)

print("Task 20: Phone Number Validation")

# Find phone number field
phone_field = driver.find_element(By.ID, "userNumber")

# Enter invalid short phone number
phone_field.send_keys("12345")

# Check phone number validation
is_valid = driver.execute_script(
    "return arguments[0].checkValidity();",
    phone_field
)

if not is_valid:
    print("Invalid phone number detected successfully.")
else:
    print("Phone number validation failed.")

print("Entered Phone Number: 12345")
print("Task 20 completed.")

time.sleep(30)
driver.quit()
