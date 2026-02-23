import time
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy


def get_text(el):
    if el.text:
        return el.text
    for attr in ["label", "value", "name"]:
        try:
            v = el.get_attribute(attr)
            if v:
                return v
        except:
            pass
    return ""


def test_004_ios_invalid_login(driver, invalid_user):
    """YOUR WORKING CODE + Centralized credentials ONLY"""
    print(f"🔒 Test 004: Using {invalid_user['description']}")

    # YOUR EXACT WORKING TIMING!
    time.sleep(5)  # reliable wait for login screen

    print("Username field label:")
    username_tf = driver.find_element(By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')
    print(f"  '{get_text(username_tf)}'")
    username_tf.clear()
    username_tf.send_keys(invalid_user["username"])  # ✅ ONLY CHANGE!

    print("Password field label:")
    password_tf = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Password')
    print(f"  '{get_text(password_tf)}'")
    password_tf.click()
    time.sleep(1)  # keyboard focus - YOUR TIMING!
    password_tf.send_keys(invalid_user["password"])  # ✅ ONLY CHANGE!

    print("Login button label:")
    login_btn = driver.find_element(By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    print(f"  '{get_text(login_btn)}'")
    login_btn.click()

    time.sleep(3)  # reliable wait for snackbar - YOUR TIMING!

    print("Error snackbar label:")
    error_el = driver.find_element(
        By.XPATH,
        '//XCUIElementTypeStaticText[@name="Incorrect credentials.\nPlease try again with valid credentials."]'
    )
    error_text = get_text(error_el)
    print(f"  '{repr(error_text)}'")

    expected = "Incorrect credentials.\nPlease try again with valid credentials."
    assert error_text == expected
    print("✅ Invalid login snackbar verified - TEST PASSED")
