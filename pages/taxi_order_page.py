from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    # Tariff locators
    TARIFF_LIST = (By.XPATH, "//div[contains(@class, 'tcard')]")
    ALL_TARIFFS = (By.CSS_SELECTOR, ".tcard")
    ACTIVE_TARIFF = (By.CSS_SELECTOR, ".tcard.active")

    # Individual tariff locators
    TARIFF_WORKING = (By.XPATH, "//div[@class='tcard-title' and text()='Рабочий']/parent::div")
    TARIFF_SLEEPY = (By.XPATH, "//div[@class='tcard-title' and text()='Сонный']/parent::div")
    TARIFF_VACATION = (By.XPATH, "//div[@class='tcard-title' and text()='Отпускной']/parent::div")
    TARIFF_TALKATIVE = (By.XPATH, "//div[@class='tcard-title' and text()='Разговорчивый']/parent::div")
    TARIFF_COMFORTING = (By.XPATH, "//div[@class='tcard-title' and text()='Утешительный']/parent::div")
    TARIFF_GLOSSY = (By.XPATH, "//div[@class='tcard-title' and text()='Глянцевый']/parent::div")

    # Tooltip locators (info icons)
    TARIFF_INFO_ICON_TEMPLATE = "//div[@class='tcard-title' and text()='{tariff_name}']/parent::div//button[contains(@class, 'tcard-i')]"
    TOOLTIP = (By.CLASS_NAME, "__react_component_tooltip")

    # Form field locators
    PHONE_FIELD = (By.XPATH, "//div[contains(@class, 'np-text') and contains(text(), 'Телефон')]")
    PAYMENT_METHOD_FIELD = (By.XPATH, "//div[contains(@class, 'pp-text') and contains(text(), 'Способ оплаты')]")
    DRIVER_COMMENT_FIELD = (By.ID, "comment")
    ORDER_REQUIREMENTS_SECTION = (By.CLASS_NAME, "reqs")

    # Requirements checkboxes
    LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//div[@class='reqs']//span[@class='slider round']")

    # Button locators
    ENTER_NUMBER_AND_ORDER_BUTTON = (By.CSS_SELECTOR, "button.smart-button")

    # Cost display
    TARIFF_COST = (By.CLASS_NAME, "tariff-cost")

    @allure.step("Check if taxi order form is displayed")
    def is_taxi_order_form_displayed(self):
        return self.is_element_displayed(self.TARIFF_LIST)

    @allure.step("Get count of all tariffs")
    def get_tariffs_count(self):
        tariffs = self.get_elements(self.ALL_TARIFFS)
        return len(tariffs)

    @allure.step("Check if active tariff exists")
    def has_active_tariff(self):
        return self.is_element_displayed(self.ACTIVE_TARIFF, timeout=5)

    @allure.step("Select tariff: {tariff_name}")
    def select_tariff(self, tariff_name):
        tariff_locators = {
            "Рабочий": self.TARIFF_WORKING,
            "Сонный": self.TARIFF_SLEEPY,
            "Отпускной": self.TARIFF_VACATION,
            "Разговорчивый": self.TARIFF_TALKATIVE,
            "Утешительный": self.TARIFF_COMFORTING,
            "Глянцевый": self.TARIFF_GLOSSY
        }
        if tariff_name in tariff_locators:
            self.click_element(tariff_locators[tariff_name])

    @allure.step("Hover over tariff info icon for: {tariff_name}")
    def hover_over_tariff_info_icon(self, tariff_name):
        # First, find the tariff card and hover over it to reveal the info icon
        tariff_locators = {
            "Рабочий": self.TARIFF_WORKING,
            "Сонный": self.TARIFF_SLEEPY,
            "Отпускной": self.TARIFF_VACATION,
            "Разговорчивый": self.TARIFF_TALKATIVE,
            "Утешительный": self.TARIFF_COMFORTING,
            "Глянцевый": self.TARIFF_GLOSSY
        }

        if tariff_name in tariff_locators:
            # Hover over the tariff card to make the info icon visible
            tariff_card = self.wait_for_element_visible(tariff_locators[tariff_name])
            self.actions.move_to_element(tariff_card).perform()

            # Small wait for icon to become visible
            import time
            time.sleep(0.3)

            # Now hover over the info icon (which should now be visible)
            info_icon_xpath = self.TARIFF_INFO_ICON_TEMPLATE.format(tariff_name=tariff_name)
            info_icon = self.driver.find_element(By.XPATH, info_icon_xpath)
            self.actions.move_to_element(info_icon).perform()

    @allure.step("Get tooltip text")
    def get_tooltip_text(self):
        # Find all tooltips and return the visible one's text
        tooltips = self.driver.find_elements(*self.TOOLTIP)
        for tooltip in tooltips:
            if tooltip.is_displayed():
                return tooltip.text
        return ""

    @allure.step("Check if tooltip is displayed")
    def is_tooltip_displayed(self):
        # Check if any tooltip is visible (with explicit wait)
        from selenium.webdriver.support.ui import WebDriverWait
        try:
            # Wait up to 3 seconds for any tooltip to become visible
            wait = WebDriverWait(self.driver, 3)
            wait.until(lambda driver: any(
                tooltip.is_displayed()
                for tooltip in driver.find_elements(*self.TOOLTIP)
            ))
            return True
        except:
            return False

    @allure.step("Check if phone field is displayed")
    def is_phone_field_displayed(self):
        return self.is_element_displayed(self.PHONE_FIELD)

    @allure.step("Check if payment method field is displayed")
    def is_payment_method_field_displayed(self):
        return self.is_element_displayed(self.PAYMENT_METHOD_FIELD)

    @allure.step("Check if driver comment field is displayed")
    def is_driver_comment_field_displayed(self):
        return self.is_element_displayed(self.DRIVER_COMMENT_FIELD)

    @allure.step("Check if order requirements section is displayed")
    def is_order_requirements_displayed(self):
        return self.is_element_displayed(self.ORDER_REQUIREMENTS_SECTION)

    @allure.step("Enable requirement: Столик для ноутбука")
    def enable_laptop_table_requirement(self):
        self.click_element(self.LAPTOP_TABLE_CHECKBOX)

    @allure.step("Click 'Ввести номер и заказать' button")
    def click_enter_number_and_order_button(self):
        self.click_element(self.ENTER_NUMBER_AND_ORDER_BUTTON)

    @allure.step("Get current tariff cost")
    def get_tariff_cost(self):
        return self.get_element_text(self.TARIFF_COST)
