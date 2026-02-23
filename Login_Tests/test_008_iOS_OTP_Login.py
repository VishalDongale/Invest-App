import re
import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from test_data import APP_CONFIG, OUTLOOK_CONFIG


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


def safe_find(driver, xpath, timeout=5):
    end = time.time() + timeout
    while time.time() < end:
        try:
            return driver.find_element(By.XPATH, xpath)
        except:
            time.sleep(1)
    return None


def switch_to_outlook(driver):
    driver.activate_app(APP_CONFIG["outlook_id"])


def switch_to_app(driver):
    driver.activate_app(APP_CONFIG["bundle_id"])


def get_otp_from_outlook(driver):
    print("\n" + "=" * 60)
    print("🎯 EXTRACTED OTP FROM OUTLOOK")
    print("=" * 60)

    switch_to_outlook(driver)
    time.sleep(3)

    print("📂 STEP 1: Find InvestBM OTP...")
    investbm_otp = safe_find(driver, '(//XCUIElementTypeStaticText[@name="InvestBM OTP"])[4]', 10)
    investbm_label = get_text(investbm_otp) if investbm_otp else "NOT FOUND"
    print(f"   InvestBM OTP label: {repr(investbm_label)}")

    print("📧 STEP 2: Find First OTP email...")
    first_otp_email = safe_find(driver, '(//XCUIElementTypeStaticText[@name="OTP"])[1]', 10)
    first_otp_label = get_text(first_otp_email) if first_otp_email else "NOT FOUND"
    print(f"   First OTP email label: {repr(first_otp_label)}")

    email_to_click = investbm_otp or first_otp_email
    if email_to_click:
        print("   ✅ Clicking email...")
        email_to_click.click()
        time.sleep(7)
    else:
        raise Exception("No OTP email found")

    print("🔑 STEP 3: Find OTP message...")
    otp_msg = safe_find(
        driver,
        '//XCUIElementTypeStaticText[contains(@name,"Your one-time password (OTP) for logging in to InvestBM is")]',
        10
    )

    if otp_msg:
        full_text = get_text(otp_msg)
        print(f"   OTP message found: {repr(full_text)}")
        otp_pattern = re.compile(r'\b(\d{4})\b')
        match = otp_pattern.search(full_text)
        if match:
            otp = match.group(1)
            print("\n" + "=" * 60)
            print(f"🎉🎉🎉 YOUR OTP IS: {otp} 🎉🎉🎉")
            print(f"📱 Use this OTP: {otp}")
            print("=" * 60 + "\n")
            return otp
        else:
            raise Exception("No 4-digit OTP found")
    else:
        raise Exception("OTP message not found")


def test_008_ios_otp_login(driver, otp_user):
    wait = WebDriverWait(driver, 30)  # Increased timeout

    # Login steps (unchanged)
    username = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')
    ))
    username.send_keys(otp_user["username"])

    password = wait.until(EC.element_to_be_clickable(
        (AppiumBy.ACCESSIBILITY_ID, 'Password')
    ))
    print(f"Password field: '{get_text(password)}'")
    password.click()

    time.sleep(1)
    password = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Password')
    password.send_keys(otp_user["password"])

    login_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeButton[@name="Login"]')
    ))
    login_btn.click()

    # OTP screen
    print("⏳ Waiting for OTP screen...")
    verify_otp_title = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeStaticText[@name="Verify OTP"]')
    ))
    print("Verify OTP title:", repr(get_text(verify_otp_title)))

    # Get and enter OTP
    otp_code = get_otp_from_outlook(driver)
    switch_to_app(driver)

    otp_field = wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//XCUIElementTypeTextField')
    ))
    otp_field.click()
    otp_field.send_keys(otp_code)

    # ✅ FIXED: Simple WebDriverWait for Summary
    print("⏳ Waiting for Summary screen...")
    summary_el = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//XCUIElementTypeOther[@name="Summary"]')
    ))
    print(f"✅ Summary found: {repr(get_text(summary_el))}")
    print("✅ Test 008 COMPLETE OTP FLOW PASSED")
