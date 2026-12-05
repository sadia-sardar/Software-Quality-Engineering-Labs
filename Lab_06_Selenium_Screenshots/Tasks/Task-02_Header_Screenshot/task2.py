
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")
    driver.maximize_window()

    time.sleep(5)

    # Locate website header
    header = driver.find_element(By.ID, "top")

    # Capture only header section
    header.screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Task-02_Header_Screenshot\header_screenshot.png"
    )

    print("Header screenshot saved successfully.")
    print("Screenshot file: header_screenshot.png")

    # Keep browser open for screenshot
    time.sleep(30)

finally:
    driver.quit()

input("Press Enter to close CMD...")
