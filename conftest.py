import os
import pytest
from appium import webdriver
from appium.options.ios import XCUITestOptions
from test_data import APP_CONFIG, USERS
from utils.device_utils import get_connected_ios_udid


@pytest.fixture(scope="function")
def driver():
    """
    Creates Appium driver for iOS.
    Device priority:
    1. Environment variable (IOS_UDID)
    2. test_data.py (APP_CONFIG)
    3. Auto-detected connected device
    """

    udid = (
        os.getenv("IOS_UDID")
        or APP_CONFIG.get("device_udid")
        or get_connected_ios_udid()
    )

    caps = {
        "platformName": "iOS",
        "deviceName": APP_CONFIG.get("device_name", "iPad"),
        "platformVersion": APP_CONFIG["ios_version"],
        "udid": udid,
        "automationName": "XCUITest",
        "bundleId": APP_CONFIG["bundle_id"],
    }

    options = XCUITestOptions().load_capabilities(caps)
    drv = webdriver.Remote("http://127.0.0.1:4723", options=options)
    drv.implicitly_wait(10)

    yield drv

    drv.quit()


@pytest.fixture(scope="session")
def platform():
    """
    Platform identifier used by Page Objects & Locators.
    """
    return "ios"


# ---------- USER FIXTURES ----------

@pytest.fixture
def default_user():
    return USERS["default"]


@pytest.fixture
def invalid_user():
    return USERS["invalid"]


@pytest.fixture
def otp_user():
    return USERS["otp_user"]


@pytest.fixture
def unauthorized_user():
    return USERS["unauthorized"]
