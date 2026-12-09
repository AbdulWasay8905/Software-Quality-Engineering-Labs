
import sys
from pathlib import Path
from datetime import datetime
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import create_driver, OUTPUT_DIR


class ScreenshotOnFailureTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = create_driver()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Intentionally incorrect title to demonstrate failure
        try:
            self.assertIn("WrongTitle", self.driver.title)
        except AssertionError:
            folder = OUTPUT_DIR / "Failures"
            folder.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = folder / f"failure_{timestamp}.png"

            self.driver.save_screenshot(str(path))
            print(f"Failure screenshot saved: {path}")
            raise

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "driver"):
            input("Screenshot captured. Press ENTER to close Chrome...")
            cls.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
