
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class RegisterPage(BasePage):

    # Locators
    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.NAME, "email")
    PASSWORD_FIELD = (By.NAME, "password")
    CONFIRM_PASSWORD_FIELD = (By.NAME, "confirm_password")

    REGISTER_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    def register(self, name, email, password, confirm_password):

        # Enter registration details
        self.enter_text(self.NAME_FIELD, name)
        self.enter_text(self.EMAIL_FIELD, email)
        self.enter_text(self.PASSWORD_FIELD, password)
        self.enter_text(
            self.CONFIRM_PASSWORD_FIELD,
            confirm_password
        )

        # Wait until register button is clickable
        button = self.wait.until(
            EC.element_to_be_clickable(self.REGISTER_BUTTON)
        )

        # Click register button
        button.click()

        # Wait for registration response
        self.wait.until(
            lambda driver:
                "Registration successful!" in driver.page_source
                or "Email already registered!" in driver.page_source
                or "Passwords do not match!" in driver.page_source
                or "All fields are required!" in driver.page_source
        )
