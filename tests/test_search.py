
from pages.search_page import SearchPage

BASE_URL = "http://127.0.0.1:5000"


def test_search_laptop(driver):
    driver.get(BASE_URL)

    search = SearchPage(driver)
    search.search_product("Laptop")

    results = driver.find_elements("css selector", ".product-card h3 a")
    product_names = [item.text.strip() for item in results]

    assert product_names == ["Laptop"]


def test_search_invalid_product(driver):
    driver.get(BASE_URL)

    search = SearchPage(driver)
    search.search_product("XYZ123")

    assert "No products found!" in driver.page_source
