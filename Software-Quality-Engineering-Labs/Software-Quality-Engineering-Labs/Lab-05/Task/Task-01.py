import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from selenium.webdriver.common.by import By
from common import URL, create_driver, save_screenshot

def run(driver):
    print("=== Exercise 01: Implicit Wait ===")
    driver.implicitly_wait(10)
    driver.get(URL)

    start = time.perf_counter()
    # This element is added to the page after a delay.
    button = driver.find_element(By.ID, "visibleAfter")
    elapsed = time.perf_counter() - start

    print("Button text:", button.text)
    print(f"Time taken to locate button: {elapsed:.2f} seconds")
    print("Implicit wait verification passed.")
    save_screenshot(driver, "Exercise-01-Implicit-Wait.png")

if __name__ == "__main__":
    browser = create_driver()
    try:
        run(browser)
        input("Press ENTER to close browser...")
    except Exception as error:
        print("Error:", error)
        input("Press ENTER to close browser...")
    finally:
        browser.quit()
