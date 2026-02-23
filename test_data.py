"""
CENTRAL TEST DATA
"""
USERS = {
    "default": {
        "username": "bmtest.vishalclient",
        "password": "Pass@12345"
    },
    "invalid": {
        "username": "invaliduser",
        "password": "wrongpass"
    },
    "otp_user": {
        "username": "otpuser",
        "password": ""
    },
    "unauthorized": {
        "username": "unauthorized",
        "password": "Pass@12345"
    }
}

APP_CONFIG = {
    "platform": "ios",
    "device_name": "iPad",
    "ios_version": "26.0",
    "device_udid": None,   #
    #"bundle_id": "com.globatech.investbmqa",
    "bundle_id": "com.brooksmacdonald.appuat",

    "outlook_id": "com.microsoft.Office.Outlook"
}


OUTLOOK_CONFIG = {
    "investbm_xpath": '(//XCUIElementTypeStaticText[@name="InvestBM OTP"])[4]',
    "otp_email_xpath": '(//XCUIElementTypeStaticText[@name="OTP"])[1]',
    "otp_message_xpath": '//XCUIElementTypeStaticText[contains(@name,"Your one-time password (OTP)")]'
}
