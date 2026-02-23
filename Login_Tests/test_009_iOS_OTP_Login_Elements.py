import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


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


def test_009_ios_otp_screen_elements(driver, otp_user):
    wait = WebDriverWait(driver, 30)
    print("=== Test 009: OTP Screen Elements ===")

    # Wait for Username field (app may still be loading)
    print("⏳ Waiting for login screen...")
    username = wait.until(EC.presence_of_element_located(
        (By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')
    ))
    username.send_keys(otp_user["username"])

    # Password field
    password = wait.until(EC.element_to_be_clickable(
        (AppiumBy.ACCESSIBILITY_ID, 'Password')
    ))
    print(f"Password field: '{get_text(password)}'")
    password.click()

    # Re-find password after click (iOS keyboard refresh)
    password = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Password')
    password.send_keys(otp_user["password"])

    # Login button
    login_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    ))
    login_btn.click()

    # Wait for OTP screen
    print("⏳ Waiting for OTP screen...")
    verify_otp_title = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeStaticText[@name="Verify OTP"]')
    ))
    print("Verify OTP title:", repr(get_text(verify_otp_title)))

    # Verify other OTP elements (now safe)
    sub_text = driver.find_element(By.XPATH,
                                   '//XCUIElementTypeStaticText[@name="Verification code has been sent. This will be valid for 10 minutes"]')
    print("Sub text:", repr(get_text(sub_text)))

    timer = driver.find_element(By.XPATH,
                                '//XCUIElementTypeStaticText[contains(@name, "Resend OTP will be enabled after")]')
    print("OTP Timer:", repr(get_text(timer)))

    try:
        invalid_otp = driver.find_element(By.XPATH,
                                          '//XCUIElementTypeStaticText[@name="OTP Verification\nInvalid OTP. Please try again."]')
        print("Invalid OTP message:", repr(get_text(invalid_otp)))
    except:
        print("Invalid OTP message: NOT FOUND (normal)")

    print("✅ Test 009 PASSED - All OTP elements verified!")
