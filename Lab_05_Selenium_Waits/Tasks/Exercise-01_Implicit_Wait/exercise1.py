
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # Apply a 10-second implicit wait
    driver.implicitly_wait(10)

    # Open DemoQA dynamic properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate the button
    btn = driver.find_element(By.ID, "enableAfter")

    print("Button text:", btn.text)

finally:
    input("Press Enter to close browser...")
    driver.quit()
