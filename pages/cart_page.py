
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    PRODUCT_NAMES = (By.CSS_SELECTOR, ".cart-product-info h3")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".cart-product-info p")
    TOTAL_AMOUNT = (By.CSS_SELECTOR, ".cart-total")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".remove-button")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, ".checkout-button")

    QUANTITY_INPUT = (By.NAME, "quantity")

    DECREASE_BUTTON = (
        By.XPATH,
        "//form[contains(@class,'quantity-form')]/button[1]"
    )

    INCREASE_BUTTON = (
        By.XPATH,
        "//form[contains(@class,'quantity-form')]/button[2]"
    )

    UPDATE_BUTTON = (
        By.XPATH,
        "//form[contains(@class,'quantity-form')]/button[@type='submit']"
    )

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def get_product_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [element.text for element in elements]

    def get_total_amount(self):
        return self.get_text(self.TOTAL_AMOUNT)

    def remove_product(self):
        self.click(self.REMOVE_BUTTON)

    def get_quantity(self):
        return self.wait.until(
            lambda driver: driver.find_element(
                *self.QUANTITY_INPUT
            )
        ).get_attribute("value")

    def increase_quantity(self):
        self.click(self.INCREASE_BUTTON)

    def decrease_quantity(self):
        self.click(self.DECREASE_BUTTON)

    def update_quantity(self):
        self.click(self.UPDATE_BUTTON)
