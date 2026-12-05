from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "timerAlertButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert = driver.switch_to.alert

    print("Alert text:", alert.text, flush=True)

    alert.accept()

    print("Timer alert accepted.", flush=True)

    print("Screenshot ke liye 10 seconds wait...", flush=True)
    time.sleep(10)

finally:
    driver.quit()