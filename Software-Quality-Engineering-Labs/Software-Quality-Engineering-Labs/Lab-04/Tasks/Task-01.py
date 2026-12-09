import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common import URL, create_driver, save_screenshot


def run(driver):
    print("\n=== Exercise 01: Simple Alert ===")
    driver.get(URL)
    driver.find_element(By.ID, "alertButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")
    WebDriverWait(driver, 10).until(lambda d: d.find_element(By.ID, "alertButton").is_displayed())
    save_screenshot(driver, "Exercise-01-Simple-Alert.png")


if __name__ == "__main__":
    browser = create_driver()
    try:
        run(browser)
    finally:
        input("Screenshot le lo, phir ENTER press karo...")
        browser.quit()
