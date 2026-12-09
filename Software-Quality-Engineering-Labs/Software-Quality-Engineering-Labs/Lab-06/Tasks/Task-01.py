import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import create_driver, OUTPUT_DIR



def main():
    driver = create_driver()
    sites = [
        ("wikipedia", "https://www.wikipedia.org"),
        ("python", "https://www.python.org"),
        ("selenium", "https://www.selenium.dev"),
    ]

    try:
        for name, url in sites:
            driver.get(url)
            time.sleep(3)
            path = OUTPUT_DIR / f"{name}_browser.png"
            driver.save_screenshot(str(path))
            print(f"Screenshot saved: {path.name}")

            # Retrieve the two alternative screenshot representations.
            screenshot_b64 = driver.get_screenshot_as_base64()
            screenshot_bytes = driver.get_screenshot_as_png()
            print("Base64 characters:", len(screenshot_b64))
            print("PNG bytes:", len(screenshot_bytes))
            input("Browser screenshot captured. Press ENTER for the next website... ")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
