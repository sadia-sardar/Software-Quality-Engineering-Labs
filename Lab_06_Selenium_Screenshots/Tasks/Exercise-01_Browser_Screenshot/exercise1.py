
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")

    # Maximize browser window
    driver.maximize_window()

    # Wait for page to load
    time.sleep(3)

    # Save browser screenshot
    driver.save_screenshot(
        r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Exercise-01_Browser_Screenshot\wikipedia_screenshot.png"
    )

    print("Screenshot saved successfully.")

    # Get screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 characters:", len(screenshot_b64))

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG bytes:", len(screenshot_bytes))

    print("Take your browser screenshot now.")
    time.sleep(30)

finally:
    driver.quit()

input("Press Enter to close CMD...")
