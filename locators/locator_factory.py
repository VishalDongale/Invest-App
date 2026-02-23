def get_locators(platform, locator_class_name):
    """
    Returns the locator class based on platform and locator class name.
    """

    if platform == "ios":
        if locator_class_name == "LoginPageLocators":
            from Brooks.Refactoring.locators.ios_locators import LoginPageLocators
            return LoginPageLocators

    else:
        if locator_class_name == "LoginPageLocators":
            from Brooks.Refactoring.locators.android_locators import LoginPageLocators
            return LoginPageLocators

    raise ValueError(f"Unknown locator class: {locator_class_name}")
