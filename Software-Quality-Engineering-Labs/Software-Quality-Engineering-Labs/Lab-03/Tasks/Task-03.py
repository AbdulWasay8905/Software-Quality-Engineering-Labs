from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

page = (Path(__file__).resolve().parents[1] / "test_pages" / "radio_buttons.html").resolve().as_uri()
driver = webdriver.Chrome()
try:
    driver.get(page)
    male = driver.find_element(By.ID, "male")
    female = driver.find_element(By.ID, "female")
    other = driver.find_element(By.ID, "other")

    male.click()
    print("Male selected:", male.is_selected())
    assert male.is_selected()
    print("Screenshot now: Male selected")
    time.sleep(10)

    female.click()
    print("Female selected:", female.is_selected())
    print("Male selected after choosing Female:", male.is_selected())
    assert female.is_selected() and not male.is_selected()
    print("Screenshot now: Female selected, Male deselected")
    time.sleep(10)

    other.click()
    print("Other selected:", other.is_selected())
    print("Female selected after choosing Other:", female.is_selected())
    assert other.is_selected() and not female.is_selected()
    print("Exercise 05 completed successfully!")
    print("Screenshot now: Other selected")
    time.sleep(30)
finally:
    driver.quit()
