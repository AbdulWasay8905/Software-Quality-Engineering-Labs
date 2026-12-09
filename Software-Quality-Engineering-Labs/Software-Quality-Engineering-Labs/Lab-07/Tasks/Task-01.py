"""
SQE Lab 07 - Form Validation using Selenium
Tasks 19-21 from the supplied lab manual.

Run:
    pip install -r requirements.txt
    python form_validation_lab07.py

The script opens the DemoQA practice form, runs the required-field and
phone-number checks, and records browser messages/observations.

Important:
DemoQA's automation-practice-form does not provide a password-confirmation
field. Task 21 is therefore reported as SKIPPED for this page rather than
pretending that a mismatch test was performed. If your instructor provides
a registration page with a confirm-password field, set FORM_URL and the
CONFIRM_PASSWORD_LOCATOR below to that page/field.
"""

import json
import os
import time
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import (
    NoSuchElementException,
    ElementClickInterceptedException,
    WebDriverException,
)

FORM_URL = os.getenv(
    "FORM_URL",
    "https://demoqa.com/automation-practice-form"
)

# Optional locator for a separate page that actually has a confirm-password
# field. Example environment value: id:confirmPassword
CONFIRM_PASSWORD_LOCATOR = os.getenv("CONFIRM_PASSWORD_LOCATOR", "")

OUTPUT_DIR = Path("lab07_results")
OUTPUT_DIR.mkdir(exist_ok=True)


def find_optional(driver, by, value):
    try:
        return driver.find_element(by, value)
    except NoSuchElementException:
        return None


def save_screenshot(driver, filename):
    try:
        driver.save_screenshot(str(OUTPUT_DIR / filename))
    except WebDriverException:
        pass


def main():
    results = {
        "lab": "SQE Lab 07 - Form Validation using Selenium",
        "form_url": FORM_URL,
        "run_at": datetime.now().isoformat(timespec="seconds"),
        "tests": [],
    }

    options = Options()
    # Uncomment the next line to run without opening a browser window:
    # options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(FORM_URL)
        time.sleep(3)

        # TASK 19: Submit the form with all required fields empty.
        submit = find_optional(driver, By.ID, "submit")
        first_name = find_optional(driver, By.ID, "firstName")

        if submit is None:
            results["tests"].append({
                "task": 19,
                "status": "ERROR",
                "observation": "Submit button with id='submit' was not found."
            })
        else:
            try:
                driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", submit
                )
                submit.click()
            except ElementClickInterceptedException:
                driver.execute_script("arguments[0].click();", submit)

            time.sleep(1)
            border_color = (
                first_name.value_of_css_property("border-color")
                if first_name else "First-name field not found"
            )
            save_screenshot(driver, "task19_required_fields.png")
            results["tests"].append({
                "task": 19,
                "status": "DONE",
                "action": "Attempted form submission with required fields empty.",
                "first_name_border_color": border_color,
                "observation": (
                    "Check the screenshot and browser page for required-field "
                    "feedback. The exact CSS color may vary with site styling."
                )
            })

        # TASK 20: Try alphabetical characters in the phone field.
        phone = find_optional(driver, By.ID, "userNumber")
        if phone is None:
            results["tests"].append({
                "task": 20,
                "status": "ERROR",
                "observation": "Phone field with id='userNumber' was not found."
            })
        else:
            phone.clear()
            phone.send_keys("ABCDEF")
            entered_value = phone.get_attribute("value")
            accepted_letters = any(ch.isalpha() for ch in entered_value)
            save_screenshot(driver, "task20_phone_validation.png")
            results["tests"].append({
                "task": 20,
                "status": "DONE",
                "test_input": "ABCDEF",
                "value_remaining_in_field": entered_value,
                "alphabetical_characters_retained": accepted_letters,
                "result": (
                    "FAIL - alphabetical characters remain in the field"
                    if accepted_letters else
                    "PASS - alphabetical characters were not retained"
                ),
                "observation": (
                    "The test checks the actual value left in the phone field; "
                    "do not assume the browser blocks letters unless the "
                    "recorded value confirms it."
                )
            })

        # TASK 21: Confirm-password mismatch.
        # The supplied lab's DemoQA page has no password/confirm-password
        # controls. Only run this test when a suitable page and locator
        # have been supplied by the instructor.
        if CONFIRM_PASSWORD_LOCATOR:
            kind, _, locator_value = CONFIRM_PASSWORD_LOCATOR.partition(":")
            locator_map = {
                "id": By.ID,
                "name": By.NAME,
                "css": By.CSS_SELECTOR,
                "xpath": By.XPATH,
            }
            by = locator_map.get(kind.lower())
            confirm_field = (
                find_optional(driver, by, locator_value)
                if by else None
            )
            password_field = (
                find_optional(driver, By.ID, "password")
                or find_optional(driver, By.NAME, "password")
            )

            if confirm_field and password_field:
                password_field.clear()
                password_field.send_keys("LabPassword123")
                confirm_field.clear()
                confirm_field.send_keys("DifferentPassword123")
                save_screenshot(driver, "task21_password_mismatch.png")
                results["tests"].append({
                    "task": 21,
                    "status": "DONE - INPUTS ENTERED",
                    "password": "LabPassword123",
                    "confirmation": "DifferentPassword123",
                    "observation": (
                        "Inspect the page's validation message after submitting "
                        "the form. A mismatch is only confirmed if the page "
                        "shows an error or prevents successful submission."
                    )
                })
            else:
                results["tests"].append({
                    "task": 21,
                    "status": "SKIPPED",
                    "observation": (
                        "Configured password/confirm-password fields were not "
                        "found. Check the locator and page URL."
                    )
                })
        else:
            results["tests"].append({
                "task": 21,
                "status": "SKIPPED - FIELD NOT PRESENT",
                "observation": (
                    "The DemoQA automation-practice-form used for Tasks 19-20 "
                    "does not contain password or confirm-password fields. "
                    "A mismatch test cannot honestly be performed on this page."
                )
            })

    except Exception as exc:
        results["run_error"] = f"{type(exc).__name__}: {exc}"
        save_screenshot(driver, "unexpected_error.png")
    finally:
        try:
            (OUTPUT_DIR / "observations.json").write_text(
                json.dumps(results, indent=4),
                encoding="utf-8"
            )
        except Exception:
            pass
        driver.quit()

    print(json.dumps(results, indent=4))
    print(f"\nResults saved in: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
