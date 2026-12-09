from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/automation-practice-form")

    first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
    first_name.send_keys("Abdul")

    driver.find_element(By.ID, "lastName").send_keys("Wasay")
    driver.find_element(By.ID, "userEmail").send_keys("abdul.wasay@example.com")

    # Click the label associated with the radio input.
    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys("3001234567")

    # Verify entered values before closing the browser.
    assert first_name.get_attribute("value") == "Abdul"
    assert driver.find_element(By.ID, "lastName").get_attribute("value") == "Wasay"
    assert driver.find_element(By.ID, "userEmail").get_attribute("value") == "abdul.wasay@example.com"
    assert driver.find_element(By.ID, "gender-radio-1").is_selected()
    assert mobile.get_attribute("value") == "3001234567"

    print("Exercise 03: Registration form values verified successfully.")
    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
    print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
    print("Gender: Male")
    print("Mobile:", mobile.get_attribute("value"))
    print("Take your screenshot now!")
    time.sleep(15)

finally:
    driver.quit()
