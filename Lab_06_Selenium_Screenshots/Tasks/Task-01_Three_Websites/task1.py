
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    # Website 1: Google
    driver.get("https://www.google.com")
    time.sleep(3)
    driver.save_screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Task-01_Three_Websites\google.png"
    )
    print("Google screenshot saved successfully.")

    # Website 2: Wikipedia
    driver.get("https://www.wikipedia.org")
    time.sleep(3)
    driver.save_screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Task-01_Three_Websites\wikipedia.png"
    )
    print("Wikipedia screenshot saved successfully.")

    # Website 3: Python
    driver.get("https://www.python.org")
    time.sleep(3)
    driver.save_screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Task-01_Three_Websites\python.png"
    )
    print("Python screenshot saved successfully.")

    print("All three screenshots captured successfully.")

    time.sleep(30)

finally:
    driver.quit()

input("Press Enter to close CMD...")
