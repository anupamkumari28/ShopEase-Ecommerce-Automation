
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.NAME, "email")
    PHONE_FIELD = (By.NAME, "phone")
    ADDRESS_FIELD = (By.NAME, "address")

    PAYMENT_METHOD = (
        By.XPATH,
        "//input[@name='payment' and @value='Cash on Delivery']"
    )

    PLACE_ORDER_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    def enter_customer_details(self, name, email, phone, address):
        self.enter_text(self.NAME_FIELD, name)
        self.enter_text(self.EMAIL_FIELD, email)
        self.enter_text(self.PHONE_FIELD, phone)
        self.enter_text(self.ADDRESS_FIELD, address)

    def select_payment_method(self):
        payment = self.wait.until(
            EC.element_to_be_clickable(self.PAYMENT_METHOD)
        )
        payment.click()

    def place_order(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.PLACE_ORDER_BUTTON)
        )
        button.click()
