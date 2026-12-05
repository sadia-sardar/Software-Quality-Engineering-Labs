
from selenium import webdriver
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open first website
driver.get("https://www.google.com")
time.sleep(2)

# Open second website
driver.get("https://www.wikipedia.org")
time.sleep(2)

# Open third website
driver.get("https://www.python.org")
time.sleep(2)

# Go Back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

# Print title after Back
print("After Back:", driver.title)

# Go Forward once
driver.forward()
time.sleep(2)

# Print title after Forward
print("After Forward:", driver.title)

# Close browser
driver.quit()
