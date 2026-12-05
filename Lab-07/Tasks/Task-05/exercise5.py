
from selenium import webdriver
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open website
driver.get("https://www.google.com")
time.sleep(2)

# Store title before refresh
title_before = driver.title
print("Title Before Refresh:", title_before)

# Refresh website
driver.refresh()
time.sleep(2)

# Store title after refresh
title_after = driver.title
print("Title After Refresh:", title_after)

# Compare both titles
if title_before == title_after:
    print("Title remained the same.")
else:
    print("Title changed.")

# Close browser
driver.quit()
