
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.checkout_page import CheckoutPage

BASE_URL = "http://127.0.0.1:5000"


def add_product_to_cart(driver, product_id=1):
    driver.get(BASE_URL + f"/add_to_cart/{product_id}")
    driver.get(BASE_URL + "/cart")

    total = driver.find_element(
        By.CSS_SELECTOR, ".cart-total"
    ).text

    return total


def test_checkout_page_opens(driver):
    add_product_to_cart(driver)
    driver.get(BASE_URL + "/checkout")

    assert "Checkout" in driver.page_source
    assert driver.find_element(By.NAME, "name").is_displayed()
    assert driver.find_element(By.NAME, "email").is_displayed()


def test_customer_details_fields(driver):
    add_product_to_cart(driver)
    driver.get(BASE_URL + "/checkout")

    assert driver.find_element(By.NAME, "phone").is_displayed()
    assert driver.find_element(By.NAME, "address").is_displayed()


def test_payment_method_available(driver):
    add_product_to_cart(driver)
    driver.get(BASE_URL + "/checkout")

    payment = driver.find_element(
        By.XPATH,
        "//input[@name='payment' and @value='Cash on Delivery']"
    )

    assert payment.is_displayed()


def test_successful_order(driver):
    expected_total = add_product_to_cart(driver)

    driver.get(BASE_URL + "/checkout")

    checkout = CheckoutPage(driver)

    checkout.enter_customer_details(
        "Test User",
        "testuser@gmail.com",
        "9876543210",
        "Patna, Bihar, India"
    )

    checkout.select_payment_method()
    checkout.place_order()

    WebDriverWait(driver, 15).until(
        lambda d: "Order Placed Successfully" in d.page_source
    )

    assert "Test User" in driver.page_source
    assert "testuser@gmail.com" in driver.page_source
    assert "Cash on Delivery" in driver.page_source

    expected_total = (
        f"₹{float(expected_total.replace('₹', '').replace(',', '')):.2f}"
    )

    assert expected_total in driver.page_source


def test_checkout_with_empty_cart(driver):
    driver.get(BASE_URL + "/checkout")

    WebDriverWait(driver, 10).until(
        lambda d: "/cart" in d.current_url
    )

    assert "Your Cart is Empty!" in driver.page_source
