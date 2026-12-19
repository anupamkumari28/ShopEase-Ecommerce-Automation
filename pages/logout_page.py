
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LogoutPage(BasePage):

    LOGOUT_LINK = (By.LINK_TEXT, "Logout")

    def logout(self):
        self.click(self.LOGOUT_LINK)

        self.wait.until(
            lambda driver: driver.current_url.endswith("/")
            and "You have been logged out successfully!" in driver.page_source
        )
