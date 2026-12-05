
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

# Find Email field
email_field = wait.until(
    EC.presence_of_element_located((By.ID, "userEmail"))
)

# Enter invalid email
email_field.send_keys("invalidemail")

# Check email validation
validation = driver.execute_script(
    "return arguments[0].checkValidity();",
    email_field
)

if validation == False:
    print("Invalid email detected successfully.")
else:
    print("Email validation failed.")

print("Exercise 2: Email Validation")
print("Entered Email: invalidemail")
print("Email validation test completed.")

time.sleep(30)
driver.quit()
