
from pages.product_page import ProductPage

BASE_URL = "http://127.0.0.1:5000"


def test_laptop_product_details(driver):
    driver.get(BASE_URL + "/product/1")

    product = ProductPage(driver)

    assert product.get_product_name() == "Laptop"
    assert product.get_product_price() == "Price: ₹45000"


def test_mobile_product_details(driver):
    driver.get(BASE_URL + "/product/3")

    product = ProductPage(driver)

    assert product.get_product_name() == "Mobile Phone"
    assert product.get_product_price() == "Price: ₹15000"


def test_invalid_product_details(driver):
    driver.get(BASE_URL + "/product/999")

    assert driver.find_element("tag name", "body").text == "Product not found!"
    assert driver.title == ""
