

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(4)

print("Task 19: Empty Fields Error Checking")

# Find and scroll to Submit button
submit_button = driver.find_element(By.ID, "submit")

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    submit_button
)

time.sleep(2)

# Click Submit
driver.execute_script("arguments[0].click();", submit_button)

time.sleep(3)

# Check required field validation
first_name = driver.find_element(By.ID, "firstName")

is_invalid = driver.execute_script(
    "return arguments[0].matches(':invalid');",
    first_name
)

if is_invalid:
    print("Empty First Name field validation detected.")
    print("Form submission prevented.")
else:
    print("Empty field validation not detected.")

print("Task 19 completed successfully.")

time.sleep(30)
driver.quit()
