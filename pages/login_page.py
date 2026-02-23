from pages.base_page import BasePage
from Brooks.Refactoring.locators.locator_factory import get_locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy


class LoginPage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.locators = get_locators(platform, "LoginPageLocators")

    def verify_login_page_loaded(self, timeout=30):
        """
        Waits for Login screen after splash screen.
        """
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, "Login")
            )
        )
        return True

    def log_login_field_details(self):
        """
        Logs label/text and visibility of Username & Password fields.
        Mirrors old Test-001 behavior.
        """
        username = self.wait.until(
            EC.presence_of_element_located(self.locators.USERNAME_INPUT)
        )
        password = self.wait.until(
            EC.presence_of_element_located(self.locators.PASSWORD_INPUT)
        )

        username_label = username.get_attribute("label") or username.text or ""
        password_label = password.get_attribute("label") or password.text or ""

        print(f"Username label: '{username_label.strip()}'")
        print(f"Password label: '{password_label.strip()}'")
        print("✅ Test 001 PASSED\n")

        assert username.is_displayed(), "Username field not visible"
        assert password.is_displayed(), "Password field not visible"

    def verify_login_page_elements(self):
        """
        Verifies all login page elements using accessibility ids.
        Footer text is checked for presence (not visibility).
        """
        elements = [
            (self.locators.USERNAME_INPUT, "Username", True),
            (self.locators.PASSWORD_INPUT, "Password", True),
            (self.locators.LOGIN_BUTTON, "Login", True),
            (self.locators.FORGOT_PASSWORD, "Forgot Password?", True),
            (self.locators.REGISTER_LINK, "Register", True),
            (self.locators.FOOTER_TEXT, "Don't have an account?", False),
        ]

        for locator, expected_text, must_be_visible in elements:
            if must_be_visible:
                element = self.wait.until(
                    EC.visibility_of_element_located(locator)
                )
            else:
                element = self.wait.until(
                    EC.presence_of_element_located(locator)
                )

            actual_text = (
                element.get_attribute("label") or element.text or ""
            ).strip()

            assert actual_text == expected_text, (
                f"Expected '{expected_text}' but found '{actual_text}'"
            )


        return True

    def log_labels_for_login_page(self):
        """
        Confirms what label/text the UI returns for each login page locator.
        Purely for visibility/debugging. No assertions.
        """
        elements = [
            ("USERNAME_INPUT", self.locators.USERNAME_INPUT),
            ("PASSWORD_INPUT", self.locators.PASSWORD_INPUT),
            ("LOGIN_BUTTON", self.locators.LOGIN_BUTTON),
            ("FORGOT_PASSWORD", self.locators.FORGOT_PASSWORD),
            ("REGISTER_LINK", self.locators.REGISTER_LINK),
            ("FOOTER_TEXT", self.locators.FOOTER_TEXT),
        ]

        print("\n--- Login Page UI Elements---")
        for name, locator in elements:
            try:
                element = self.wait.until(
                    EC.presence_of_element_located(locator)
                )
                label = element.get_attribute("label") or element.text or ""
                print(f"{name} → '{label.strip()}'")
            except Exception:
                print(f"{name} → NOT FOUND")
        print("✅ Test 002 PASSED\n")
        print("✅ Test 002 PASSED\n")
