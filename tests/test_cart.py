
from pages.cart_page import CartPage

BASE_URL = "http://127.0.0.1:5000"


def test_add_laptop_to_cart(driver):
    driver.get(BASE_URL + "/add_to_cart/1")

    cart = CartPage(driver)

    assert "Laptop" in cart.get_product_names()


def test_verify_product_price(driver):
    driver.get(BASE_URL + "/add_to_cart/1")

    cart = CartPage(driver)

    assert "Price: ₹45000" in cart.get_product_prices()


def test_add_multiple_products(driver):
    driver.get(BASE_URL + "/add_to_cart/1")
    driver.get(BASE_URL + "/add_to_cart/2")

    cart = CartPage(driver)

    assert cart.get_product_names() == ["Laptop", "Headphones"]


def test_verify_cart_total(driver):
    driver.get(BASE_URL + "/add_to_cart/1")
    driver.get(BASE_URL + "/add_to_cart/2")

    cart = CartPage(driver)

    assert cart.get_total_amount() == "₹46500"


def test_remove_product_from_cart(driver):
    driver.get(BASE_URL + "/add_to_cart/1")

    cart = CartPage(driver)
    cart.remove_product()

    assert "Your Cart is Empty!" in driver.page_source
