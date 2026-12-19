
from pages.login_page import LoginPage
from pages.logout_page import LogoutPage

BASE_URL = "http://127.0.0.1:5000"
TEST_EMAIL = "anupam8091@gmail.com"
TEST_PASSWORD = "anu@123"


def test_valid_logout(driver):

    # Step 1: Open login page
    driver.get(BASE_URL + "/login")

    # Step 2: Login first
    login = LoginPage(driver)
    login.login(TEST_EMAIL, TEST_PASSWORD)

    assert driver.current_url == BASE_URL + "/"

    # Step 3: Perform logout
    logout = LogoutPage(driver)
    logout.logout()

    # Step 4: Verify logout
    assert driver.current_url == BASE_URL + "/"
    assert "You have been logged out successfully!" in driver.page_source
    assert "Welcome! You are logged in." not in driver.page_source
    assert "Logout" not in driver.page_source
