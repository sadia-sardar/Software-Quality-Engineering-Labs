
from selenium import webdriver
import time

# Launch Chrome
driver = webdriver.Chrome()

# First website
driver.get("https://www.google.com")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)

# Second website
driver.get("https://www.wikipedia.org")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

# Third website
driver.get("https://www.python.org")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)

# Go Back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("After Back Twice:", driver.title)

# Go Forward once
driver.forward()
time.sleep(2)

print("After Forward Once:", driver.title)

# Close browser
driver.quit()
