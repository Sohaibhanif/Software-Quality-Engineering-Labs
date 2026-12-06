import unittest
from selenium import webdriver
from datetime import datetime
import os

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.folder = r"C:\Users\usman\OneDrive\Pictures\Screenshots"
        os.makedirs(self.folder, exist_ok=True)

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            self.assertIn("Google", self.driver.title)
            print("Test passed successfully!")

        except AssertionError:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"failure_{timestamp}.png"
            path = os.path.join(self.folder, filename)
            self.driver.save_screenshot(path)
            print("Failure screenshot saved:", path)
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
