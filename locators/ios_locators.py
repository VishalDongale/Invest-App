from appium.webdriver.common.appiumby import AppiumBy

# ---------- APP LAUNCH ----------
class AppLaunchLocators:
    APP_LOGO = (AppiumBy.ACCESSIBILITY_ID, "appLogo")


# ---------- LOGIN PAGE ----------
class LoginPageLocators:
        USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Username")
        PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Password")
        LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Login")
        FORGOT_PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "Forgot Password?")
        REGISTER_LINK = (AppiumBy.ACCESSIBILITY_ID, "Register")
        FOOTER_TEXT = (AppiumBy.ACCESSIBILITY_ID, "Don't have an account?  ")


# ---------- OTP PAGE ----------
class OTPPageLocators:
    OTP_INPUT = (AppiumBy.ACCESSIBILITY_ID, "otpInput")
    VERIFY_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "verifyOtp")
    RESEND_OTP = (AppiumBy.ACCESSIBILITY_ID, "resendOtp")
    OTP_ERROR = (AppiumBy.ACCESSIBILITY_ID, "otpError")


# ---------- DASHBOARD / MENU ----------
class MenuPageLocators:
    HAMBURGER_MENU = (AppiumBy.ACCESSIBILITY_ID, "menuButton")
    HOME_MENU = (AppiumBy.ACCESSIBILITY_ID, "homeMenu")
    PROFILE_MENU = (AppiumBy.ACCESSIBILITY_ID, "profileMenu")
    LOGOUT_MENU = (AppiumBy.ACCESSIBILITY_ID, "logoutMenu")

