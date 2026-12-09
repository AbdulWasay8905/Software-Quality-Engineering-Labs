import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common import URL, create_driver, save_screenshot

def run(driver):
    print("=== Exercise 02: Explicit Wait ===")
    driver.get(URL)
    wait = WebDriverWait(driver, 15)

    # Wait until the delayed button is visible and enabled.
    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button.click()
    print("Button clicked after it became clickable.")

    # Wait until the color-change element is visible.
    element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change element visible:", element.text)

    # Also verify the button that appears after a delay.
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Delayed visible button:", visible_button.text)
    print("Explicit wait verification passed.")
    save_screenshot(driver, "Exercise-02-Explicit-Wait.png")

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
