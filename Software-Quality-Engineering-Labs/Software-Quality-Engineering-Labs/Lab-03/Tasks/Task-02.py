from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

page = (Path(__file__).resolve().parents[1] / "test_pages" / "form_elements.html").resolve().as_uri()
driver = webdriver.Chrome()

try:
    driver.get(page)

    checkbox = driver.find_element(By.ID, "subscribe")

    initial_state = checkbox.is_selected()
    print("Initial checkbox state:", initial_state)

    checkbox.click()
    after_first_click = checkbox.is_selected()
    print("State after first click:", after_first_click)
    assert after_first_click != initial_state, "Checkbox state did not change after first click."

    checkbox.click()
    after_second_click = checkbox.is_selected()
    print("State after second click:", after_second_click)
    assert after_second_click == initial_state, "Checkbox did not return to its original state."

    print("Exercise 04: Checkbox verification passed.")
    time.sleep(30)

finally:
    driver.quit()
