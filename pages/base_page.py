from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)

    @allure.step("Wait for element to be visible: {locator}")
    def wait_for_element_visible(self, locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Wait for element to be clickable: {locator}")
    def wait_for_element_clickable(self, locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Click element: {locator}")
    def click_element(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step("Enter text '{text}' into field: {locator}")
    def enter_text(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Get text from element: {locator}")
    def get_element_text(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text

    @allure.step("Check if element is displayed: {locator}")
    def is_element_displayed(self, locator, timeout=10):
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    @allure.step("Hover over element: {locator}")
    def hover_over_element(self, locator):
        element = self.wait_for_element_visible(locator)
        self.actions.move_to_element(element).perform()

    @allure.step("Get attribute '{attribute}' from element: {locator}")
    def get_element_attribute(self, locator, attribute):
        element = self.wait_for_element_visible(locator)
        return element.get_attribute(attribute)

    @allure.step("Wait for element to disappear: {locator}")
    def wait_for_element_invisible(self, locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Get all elements matching: {locator}")
    def get_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Wait for element to contain text '{text}': {locator}")
    def wait_for_text_in_element(self, locator, text, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.text_to_be_present_in_element(locator, text))
