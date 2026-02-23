import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def tap_key(driver, name: str):
    xpath = f'//XCUIElementTypeKey[@name="{name}"]'
    driver.find_element(By.XPATH, xpath).click()


def tap_shift(driver):
    driver.find_element(By.XPATH, '//XCUIElementTypeButton[@name="shift"]').click()


def tap_more_symbols(driver):
    driver.find_element(By.XPATH, '(//XCUIElementTypeKey[@name="more"])[1]').click()


def tap_more_symbols_2(driver):
    driver.find_element(By.XPATH, '//XCUIElementTypeButton[@name="#+="]').click()


def type_password_via_keyboard(driver, password: str):
    on_numbers = False
    on_symbols = False

    for ch in password:
        if ch.isalpha():
            if on_numbers or on_symbols:
                driver.find_element(By.XPATH, '//XCUIElementTypeButton[@name="ABC"]').click()
                on_numbers = False
                on_symbols = False

            if ch.isupper():
                tap_shift(driver)
                tap_key(driver, ch.upper())
            else:
                tap_key(driver, ch.lower())

        elif ch.isdigit():
            if not on_numbers:
                tap_more_symbols(driver)
                on_numbers = True
                on_symbols = False
            tap_key(driver, ch)

        else:
            if ch in ['@', '-', '_', '/', ':', ';', '(', ')', '&']:
                if not on_numbers:
                    tap_more_symbols(driver)
                    on_numbers = True
                tap_key(driver, ch)
            else:
                if not on_symbols:
                    if not on_numbers:
                        tap_more_symbols(driver)
                        on_numbers = True
                    tap_more_symbols_2(driver)
                    on_symbols = True
                tap_key(driver, ch)

        time.sleep(0.01)


@pytest.mark.flaky(3)
def test_007_ios_keyboard_login(driver, default_user):  # Fixed fixture name
    wait = WebDriverWait(driver, 20)
    print("🔑 Test 007: iOS Keyboard Password Typing STARTED")

    # Username
    username = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')
    ))
    username.clear()
    username.send_keys(default_user["username"])
    print("✅ Username entered")

    # Focus password → Keyboard appears
    password = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeTextField[@name="Password"]')
    ))
    password.click()
    time.sleep(2)  # Keyboard animation
    print("✅ Password field focused - Keyboard visible")

    # Type via REAL iOS keyboard (proven logic)
    type_password_via_keyboard(driver, default_user["password"])
    print(f"✅ Password typed via keyboard")

    # Login
    time.sleep(2)
    login_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    ))
    login_btn.click()
    print("✅ Login clicked")

    # Verify Summary screen
    summary = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeOther[@name="Summary"]')
    ))
    print("✅ Summary screen reached")
    print("🎉 Test 007 PASSED - Keyboard login works!")
