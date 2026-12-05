
import unittest
from selenium import webdriver
import time

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")

            # Check Google page title
            assert "Google" in self.driver.title

            print("Test passed successfully.")

        except AssertionError:
            self.driver.save_screenshot(
                r"C:\Users\lenovo\OneDrive\Desktop\Software-Quality-Engineering-Labs\Lab_06_Selenium_Screenshots\Output\Exercise-03_Failure_Screenshot\failure_screenshot.png"
            )

            print("Test failed. Screenshot saved.")
            raise

    def tearDown(self):
        time.sleep(20)
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
