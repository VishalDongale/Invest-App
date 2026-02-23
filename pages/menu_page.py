from pages.base_page import BasePage
from locators.locator_factory import get_locators

class MenuPage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.locators = get_locators(platform, "MenuPageLocators")

    def open_menu(self):
        self.click(self.locators.HAMBURGER_MENU)

    def is_home_visible(self):
        return self.is_visible(self.locators.HOME_MENU)

    def is_profile_visible(self):
        return self.is_visible(self.locators.PROFILE_MENU)

    def logout(self):
        self.click(self.locators.LOGOUT_MENU)
