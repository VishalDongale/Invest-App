from pages.login_page import LoginPage


def test_002_ios_login_page_elements(driver, platform):
    login = LoginPage(driver, platform)

    assert login.verify_login_page_loaded(), "Login page did not load"
    assert login.verify_login_page_elements(), "Login page elements verification failed"
    login.log_labels_for_login_page()