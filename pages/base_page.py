
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException
)


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_url(self, url):
        self.driver.get(url)

    def click(self, locator):

        for attempt in range(3):
            try:
                element = self.wait.until(
                    EC.element_to_be_clickable(locator)
                )

                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    element
                )

                element.click()
                return

            except (
                StaleElementReferenceException,
                ElementClickInterceptedException
            ):
                if attempt == 2:
                    raise

    def enter_text(self, locator, text):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text
