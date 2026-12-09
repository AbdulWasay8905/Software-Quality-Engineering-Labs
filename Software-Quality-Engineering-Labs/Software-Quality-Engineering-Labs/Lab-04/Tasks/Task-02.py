
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common import URL, create_driver, save_screenshot


def run(driver):
    print("\n=== Exercise 02: Confirm Dialog ===")

    driver.get(URL)

    # Click confirmation button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert

    print("Confirm text:", confirm.text)

    # Click Cancel
    confirm.dismiss()

    # Verify page response
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    print("Page result:", result.text)

    assert "Cancel" in result.text

    print("Confirm dialog verification passed.")

    # Save browser screenshot
    save_screenshot(driver, "Exercise-02-Confirm-Dialog.png")


if __name__ == "__main__":
    browser = create_driver()

    try:
        run(browser)

        input(
            "\nScreenshot le lo. "
            "Browser close karne ke liye ENTER press karo..."
        )

    except Exception as error:
        print("Error:", error)
        input("Error check karne ke baad ENTER press karo...")

    finally:
        input("Press ENTER to close browser...")
        browser.quit()
