from pages.base_page import BasePage
from locators.locator_factory import get_locators

class OTPPage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.locators = get_locators(platform, "OTPPageLocators")

    def verify_otp_page_loaded(self):
        return self.is_visible(self.locators.VERIFY_BUTTON)

    def enter_otp(self, otp):
        self.type(self.locators.OTP_INPUT, otp)

    def tap_verify(self):
        self.click(self.locators.VERIFY_BUTTON)

    def resend_otp(self):
        self.click(self.locators.RESEND_OTP)

    def is_error_displayed(self):
        return self.is_visible(self.locators.OTP_ERROR)
