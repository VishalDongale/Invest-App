import time

import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def get_label(el):
    return el.get_attribute("label") or el.text or el.get_attribute("name")


def test_010_ios_all_menus_complete_flow(driver, default_user):  # ✅ Centralized fixture!
    wait = WebDriverWait(driver, 20)

    print("=== Test 010: All Menus Complete Flow ===")

    # LOGIN (CENTRALIZED!)
    username_field = wait.until(
        EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeTextField[@name="Username"]')))
    username_field.send_keys(default_user["username"])  # ✅ From test_data.py!


    password_field = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'Password')))
    password_field.click()

    # Re-find after keyboard opens
    time.sleep(1)
    password_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Password')
    password_field.send_keys(default_user["password"])  # ✅ Centralized!

    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Login"]')))
    login_btn.click()

    # Wait for Summary
    summary_el = wait.until(EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeOther[@name="Summary"]')))
    print(f"✅ Summary screen: '{get_label(summary_el)}'")

    # CLICK ALL MENUS BUTTON
    all_menus_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton')))
    all_menus_btn.click()

    # YOUR EXACT ELEMENTS (Centralized locators ready for locators.py)
    elements = {
        "All Menus Title": '//XCUIElementTypeStaticText[@name="All Menus"]',
        "Settings Button": '//XCUIElementTypeApplication[@name="InvestBM-QA"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeButton[1]',
        "Logout Button": '//XCUIElementTypeApplication[@name="InvestBM-QA"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeButton[2]',
        "Home Tile": '//XCUIElementTypeImage[@name="Home"]',
        "Dashboard Tile": '//XCUIElementTypeStaticText[@name="Dashboard"]',
        "Holdings Tile": '//XCUIElementTypeStaticText[@name="Holdings"]',
        "Transactions Tile": '//XCUIElementTypeStaticText[@name="Transactions"]',
        "Performance Overview Tile": '//XCUIElementTypeStaticText[@name="Performance Overview"]',
        "Documents Tile": '//XCUIElementTypeStaticText[@name="Documents"]',
        "Other Documents Tile": '//XCUIElementTypeStaticText[@name="Other Documents"]',
        "Help And FAQs Tile": '//XCUIElementTypeStaticText[@name="Help and FAQs"]',
        "Help Center Link": '//XCUIElementTypeStaticText[@name="Help Centre"]',
        "Terms and Conditions Link": '//XCUIElementTypeStaticText[@name="Terms & Conditions"]',
        "Privacy Notice Link": '//XCUIElementTypeStaticText[@name="Privacy Notice"]',
    }

    print("\n=== ALL MENUS PAGE ELEMENTS (14 Elements) ===")
    all_found = True

    for name, xpath in elements.items():
        try:
            el = wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
            label = get_label(el)
            print(f"✅ {name}: '{label}'")
        except Exception as e:
            print(f"❌ {name}: NOT FOUND - {str(e)[:50]}...")
            all_found = False

    assert all_found, "Some All Menus elements missing"
    print("\n✅ Test 010 PASSED - 14 All Menus Elements Verified!")
