
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SearchPage(BasePage):

    SEARCH_FIELD = (By.NAME, "q")
    SEARCH_BUTTON = (By.XPATH, "//button[@type='submit']")

    def search_product(self, product_name):
        self.enter_text(self.SEARCH_FIELD, product_name)
        self.click(self.SEARCH_BUTTON)

        self.wait.until(
            lambda driver: "/search" in driver.current_url
        )
