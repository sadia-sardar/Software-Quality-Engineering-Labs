
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Wait until button becomes clickable
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    btn.click()
    print("Button clicked after it became clickable.")

    # Wait until color change element is visible
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color change element visible:", elem.text)

    # Keep browser open for screenshot
    time.sleep(20)

finally:
    driver.quit()

input("Press Enter to close CMD...")
