
from pages.login_page import LoginPage


BASE_URL = "http://127.0.0.1:5000"

TEST_EMAIL = "anupam8091@gmail.com"
TEST_PASSWORD = "anu@123"


def test_valid_login(driver):
    driver.get(BASE_URL + "/login")

    login = LoginPage(driver)
    login.login(TEST_EMAIL, TEST_PASSWORD)

    assert driver.current_url == BASE_URL + "/"


def test_invalid_login(driver):
    driver.get(BASE_URL + "/login")

    login = LoginPage(driver)
    login.login(TEST_EMAIL, "WrongPassword123")

    assert "Invalid email or password!" in driver.page_source
