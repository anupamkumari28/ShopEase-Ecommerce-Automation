
from uuid import uuid4
from pages.register_page import RegisterPage

BASE_URL = "http://127.0.0.1:5000"


def test_valid_registration(driver):
    driver.get(BASE_URL + "/register")

    register = RegisterPage(driver)

    unique_email = f"testuser_{uuid4().hex[:8]}@gmail.com"

    register.register(
        "Test User",
        unique_email,
        "Test@123",
        "Test@123"
    )

    assert "Registration successful!" in driver.page_source


def test_existing_email(driver):
    driver.get(BASE_URL + "/register")

    register = RegisterPage(driver)

    register.register(
        "Anupam",
        "anupam8091@gmail.com",
        "anu@123",
        "anu@123"
    )

    assert "Email already registered!" in driver.page_source


def test_password_mismatch(driver):
    driver.get(BASE_URL + "/register")

    register = RegisterPage(driver)

    register.register(
        "Test User",
        "newuser2026@gmail.com",
        "Test@123",
        "Wrong@123"
    )

    assert "Passwords do not match!" in driver.page_source
