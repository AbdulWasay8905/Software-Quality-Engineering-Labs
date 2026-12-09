
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common import create_driver, OUTPUT_DIR

def main():
    driver = create_driver()

    try:
        driver.get("https://www.python.org")

        header = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "header")
            )
        )

        time.sleep(2)

        path = OUTPUT_DIR / "python_header_only.png"
        header.screenshot(str(path))

        print(f"Header screenshot saved: {path}")

        input("Screenshot captured. Press ENTER to close Chrome...")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()
