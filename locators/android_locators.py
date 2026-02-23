from appium.webdriver.common.appiumby import AppiumBy

class AppLaunchLocators:
    APP_LOGO = (AppiumBy.ACCESSIBILITY_ID, "appLogo")


class LoginPageLocators:
    USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "usernameField")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "passwordField")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "loginButton")
    OTP_LOGIN_LINK = (AppiumBy.ACCESSIBILITY_ID, "otpLogin")
    ERROR_MESSAGE = (AppiumBy.ACCESSIBILITY_ID, "loginError")


class OTPPageLocators:
    OTP_INPUT = (AppiumBy.ACCESSIBILITY_ID, "otpInput")
    VERIFY_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "verifyOtp")
    RESEND_OTP = (AppiumBy.ACCESSIBILITY_ID, "resendOtp")
    OTP_ERROR = (AppiumBy.ACCESSIBILITY_ID, "otpError")


class MenuPageLocators:
    HAMBURGER_MENU = (AppiumBy.ACCESSIBILITY_ID, "menuButton")
    HOME_MENU = (AppiumBy.ACCESSIBILITY_ID, "homeMenu")
    PROFILE_MENU = (AppiumBy.ACCESSIBILITY_ID, "profileMenu")
    LOGOUT_MENU = (AppiumBy.ACCESSIBILITY_ID, "logoutMenu")
