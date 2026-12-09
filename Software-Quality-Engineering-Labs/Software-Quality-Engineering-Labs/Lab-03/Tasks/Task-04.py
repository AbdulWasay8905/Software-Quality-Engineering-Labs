from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

page = (Path(__file__).resolve().parents[1] / "test_pages" / "dropdown.html").resolve().as_uri()
driver = webdriver.Chrome()
try:
    driver.get(page)
    dropdown = Select(driver.find_element(By.ID, "course"))

    dropdown.select_by_visible_text("Python")
    print("Selected by visible text:", dropdown.first_selected_option.text)
    time.sleep(5)

    dropdown.select_by_index(2)
    print("Selected by index:", dropdown.first_selected_option.text)
    time.sleep(5)

    dropdown.select_by_value("selenium")
    print("Selected by value:", dropdown.first_selected_option.text)
    assert dropdown.first_selected_option.text == "Selenium"

    print("Exercise 06 completed successfully!")
    print("Screenshot now: Selenium selected")
    time.sleep(30)
finally:
    driver.quit()
