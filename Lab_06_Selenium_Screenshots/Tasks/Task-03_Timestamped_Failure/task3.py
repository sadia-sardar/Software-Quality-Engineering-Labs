
import unittest
from selenium import webdriver
from datetime import datetime
import os
import time

class TimestampScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")

            # Intentionally incorrect title for failure testing
            assert "WrongTitle" in self.driver.title

        except AssertionError:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            screenshot_path = (
                r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Task-03_Timestamped_Failure"
            )

            filename = os.path.join(
                screenshot_path,
                f"failure_{timestamp}.png"
            )

            self.driver.save_screenshot(filename)

            print("Test failed. Screenshot saved:", filename)

            raise

    def tearDown(self):
        time.sleep(30)
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
