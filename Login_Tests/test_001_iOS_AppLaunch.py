from pages.login_page import LoginPage


def test_001_ios_app_launch(driver, platform):
    login = LoginPage(driver, platform)
    assert login.verify_login_page_loaded(), "Login page did not load"
    login.log_login_field_details()




