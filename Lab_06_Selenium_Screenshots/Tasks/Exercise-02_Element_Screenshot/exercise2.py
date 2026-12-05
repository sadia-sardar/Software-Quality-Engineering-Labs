
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")

    driver.maximize_window()

    time.sleep(3)

    # Locate Google logo
    logo = driver.find_element(By.ID, "hplogo")

    # Save only logo screenshot
    logo.screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Exercise-02_Element_Screenshot\google_logo.png"
    )

    print("Element screenshot saved successfully.")
    print("Screenshot file: google_logo.png")

    # Keep browser open for screenshot
    time.sleep(30)

finally:
    driver.quit()

input("Press Enter to close CMD...")
