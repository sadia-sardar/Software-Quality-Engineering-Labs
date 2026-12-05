
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# Fill First Name
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Sadia")

# Fill Last Name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Sardar")

# Fill Email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("sadia123@gmail.com")

# Select Gender
driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

# Enter Mobile Number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03001234567")

# Verify entered values
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender: Male")
print("Mobile Number:", mobile.get_attribute("value"))

time.sleep(3)
driver.quit()
