import time
import pytest
from selenium.webdriver.common.by import By


def get_text(el):
    return el.get_attribute("label") or el.text or ""


def test_003_blank_login(driver):
    time.sleep(10)

    login_btn = driver.find_element(By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    login_btn.click()
    time.sleep(1)

    username_err = driver.find_element(By.XPATH, '//XCUIElementTypeStaticText[@name="Username Required"]')
    password_err = driver.find_element(By.XPATH, '//XCUIElementTypeStaticText[@name="Password Required"]')

    print("Username error:", get_text(username_err))
    print("Password error:", get_text(password_err))

    assert "Username Required" in get_text(username_err)
    assert "Password Required" in get_text(password_err)
    print("✅ Test 003 PASSED")
