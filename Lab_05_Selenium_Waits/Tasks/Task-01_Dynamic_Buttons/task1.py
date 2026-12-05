
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Button 1: Wait until enabled
    btn1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    btn1.click()
    print("Button 1 clicked successfully.")

    # Button 2: Wait until clickable
    btn2 = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    btn2.click()
    print("Button 2 clicked successfully.")

    # Button 3: Wait until visible and clickable
    btn3 = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    btn3.click()
    print("Button 3 clicked successfully.")

    print("All dynamic buttons interacted successfully.")

    # Keep browser open for screenshot
    time.sleep(30)

finally:
    driver.quit()

input("Press Enter to close CMD...")
