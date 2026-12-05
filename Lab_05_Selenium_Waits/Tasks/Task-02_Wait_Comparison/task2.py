
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Implicit Wait Test
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    driver.implicitly_wait(10)

    start_time = time.time()

    element = driver.find_element(By.ID, "visibleAfter")

    implicit_time = time.time() - start_time

    print("Implicit Wait:")
    print("Element located:", element.text)
    print("Time taken:", round(implicit_time, 2), "seconds")

    time.sleep(20)

finally:
    driver.quit()


# Explicit Wait Test
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start_time = time.time()

    element = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    explicit_time = time.time() - start_time

    print("\nExplicit Wait:")
    print("Element located:", element.text)
    print("Time taken:", round(explicit_time, 2), "seconds")

    print("\nComparison completed successfully.")

    time.sleep(20)

finally:
    driver.quit()

input("Press Enter to close CMD...")
