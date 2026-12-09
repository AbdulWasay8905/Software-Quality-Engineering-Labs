
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common import URL, create_driver, save_screenshot


def run(driver):
    driver.get(URL)

    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)

    prompt.send_keys("Abdul Wasay")
    prompt.accept()

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Prompt response:", result.text)

    save_screenshot(driver, "Exercise-03-Prompt-Dialog.png")


if __name__ == "__main__":
    driver = create_driver()

    try:
        run(driver)
        input("Press ENTER to close browser...")

    finally:
        driver.quit()
