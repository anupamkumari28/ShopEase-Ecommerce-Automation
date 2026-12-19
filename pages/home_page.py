
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.XPATH, "//form[@action='/search']//button")
    CART_LINK = (By.LINK_TEXT, "View Shopping Cart")

    def search_product(self, product_name):
        self.enter_text(self.SEARCH_BOX, product_name)
        self.click(self.SEARCH_BUTTON)

    def open_cart(self):
        self.click(self.CART_LINK)

    def add_product_to_cart(self, product_name):
        product = (
            By.XPATH,
            f"//h3[normalize-space()='{product_name}']"
            "/following-sibling::a//button"
        )
        self.click(product)
