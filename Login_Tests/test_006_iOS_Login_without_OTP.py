import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy


def get_label(el):
    return el.get_attribute("label") or el.text or el.get_attribute("name")


def test_006_ios_login_no_otp(driver, default_user):
    wait = WebDriverWait(driver, 20)

    username = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')
    ))
    print(f"Username: '{get_label(username)}'")
    username.send_keys(default_user["username"])

    password = wait.until(EC.visibility_of_element_located(
        (AppiumBy.ACCESSIBILITY_ID, 'Password')
    ))
    print(f"Password: '{get_label(password)}'")
    password.send_keys(default_user["password"])

    login_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    ))
    print(f"Login: '{get_label(login_btn)}'")
    login_btn.click()

    summary = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeOther[@name="Summary"]')
    ))
    print(f"Summary: '{get_label(summary)}'")

    print("✅ Test 006 PASSED")
