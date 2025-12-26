from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage


class DriveOrderPage(BasePage):
    # Tariff locators
    TARIFF_LIST = (By.CLASS_NAME, "drive-tariff-list")
    ALL_TARIFFS = (By.CSS_SELECTOR, ".drive-tariff-item")

    # Individual tariff locators
    TARIFF_EVERYDAY = (By.XPATH, "//div[contains(@class, 'drive-tariff-item')]//div[text()='Повседневный']")
    TARIFF_HIKING = (By.XPATH, "//div[contains(@class, 'drive-tariff-item')]//div[text()='Походный']")
    TARIFF_LUXURY = (By.XPATH, "//div[contains(@class, 'drive-tariff-item')]//div[text()='Роскошный']")

    # Form field locators
    ADD_LICENSE_FIELD = (By.ID, "add-license")
    PAYMENT_METHOD_FIELD = (By.ID, "payment-method")
    ORDER_REQUIREMENTS_SECTION = (By.CLASS_NAME, "order-requirements")

    # Button locators
    ENTER_LICENSE_AND_BOOK_BUTTON = (By.XPATH, "//button[text()='Ввести права и забронировать']")

    @allure.step("Check if Drive order form is displayed")
    def is_drive_order_form_displayed(self):
        return self.is_element_displayed(self.TARIFF_LIST)

    @allure.step("Get count of Drive tariffs")
    def get_tariffs_count(self):
        tariffs = self.get_elements(self.ALL_TARIFFS)
        return len(tariffs)

    @allure.step("Select Drive tariff: {tariff_name}")
    def select_tariff(self, tariff_name):
        tariff_locators = {
            "Повседневный": self.TARIFF_EVERYDAY,
            "Походный": self.TARIFF_HIKING,
            "Роскошный": self.TARIFF_LUXURY
        }
        if tariff_name in tariff_locators:
            self.click_element(tariff_locators[tariff_name])

    @allure.step("Click 'Ввести права и забронировать' button")
    def click_enter_license_and_book_button(self):
        self.click_element(self.ENTER_LICENSE_AND_BOOK_BUTTON)


class DriveLicenseWindow(BasePage):
    # Window locators
    LICENSE_WINDOW = (By.CLASS_NAME, "license-window")

    # Field locators
    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    BIRTH_DATE_FIELD = (By.ID, "birth-date")
    LICENSE_NUMBER_FIELD = (By.ID, "license-number")

    # Button locators
    ADD_BUTTON = (By.XPATH, "//button[text()='Добавить']")
    CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'license-window')]//button[text()='Отмена']")

    @allure.step("Check if license data window is displayed")
    def is_license_window_displayed(self):
        return self.is_element_displayed(self.LICENSE_WINDOW)

    @allure.step("Enter first name: {first_name}")
    def enter_first_name(self, first_name):
        self.enter_text(self.FIRST_NAME_FIELD, first_name)

    @allure.step("Enter last name: {last_name}")
    def enter_last_name(self, last_name):
        self.enter_text(self.LAST_NAME_FIELD, last_name)

    @allure.step("Enter birth date: {birth_date}")
    def enter_birth_date(self, birth_date):
        self.enter_text(self.BIRTH_DATE_FIELD, birth_date)

    @allure.step("Enter license number: {license_number}")
    def enter_license_number(self, license_number):
        self.enter_text(self.LICENSE_NUMBER_FIELD, license_number)

    @allure.step("Click 'Добавить' button")
    def click_add_button(self):
        self.click_element(self.ADD_BUTTON)


class DriveCompletedWindow(BasePage):
    # Window locators
    COMPLETED_WINDOW = (By.CLASS_NAME, "drive-completed-window")
    WINDOW_TITLE = (By.XPATH, "//div[contains(@class, 'drive-completed-window')]//div[contains(text(), 'Машина забронирована')]")

    # Description and timer
    FREE_WAITING_TEXT = (By.XPATH, "//div[contains(text(), 'Бесплатное ожидание')]")
    WAITING_TIMER = (By.CLASS_NAME, "waiting-timer")

    # Tariff image and name
    TARIFF_IMAGE = (By.CLASS_NAME, "drive-tariff-image")
    TARIFF_NAME = (By.CLASS_NAME, "drive-tariff-name")

    # Button locators
    CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'drive-completed-window')]//button[text()='Отменить']")

    # Info block locators
    CAR_ADDRESS = (By.XPATH, "//div[contains(text(), 'Адрес машины')]/following-sibling::div")
    INFO_BLOCK_TITLE = (By.XPATH, "//div[text()='Еще про поездку']")
    COST_VALUE = (By.XPATH, "//div[contains(text(), 'Стоимость')]/following-sibling::div")

    @allure.step("Check if Drive completed window is displayed")
    def is_completed_window_displayed(self):
        return self.is_element_displayed(self.COMPLETED_WINDOW)

    @allure.step("Check if 'Машина забронирована' title is displayed")
    def is_car_booked_title_displayed(self):
        return self.is_element_displayed(self.WINDOW_TITLE)

    @allure.step("Check if 'Бесплатное ожидание' text is displayed")
    def is_free_waiting_text_displayed(self):
        return self.is_element_displayed(self.FREE_WAITING_TEXT)

    @allure.step("Check if waiting timer is displayed")
    def is_waiting_timer_displayed(self):
        return self.is_element_displayed(self.WAITING_TIMER)

    @allure.step("Check if tariff image is displayed")
    def is_tariff_image_displayed(self):
        return self.is_element_displayed(self.TARIFF_IMAGE)

    @allure.step("Check if tariff name is displayed")
    def is_tariff_name_displayed(self):
        return self.is_element_displayed(self.TARIFF_NAME)

    @allure.step("Get car address")
    def get_car_address(self):
        return self.get_element_text(self.CAR_ADDRESS)

    @allure.step("Get cost value")
    def get_cost_value(self):
        return self.get_element_text(self.COST_VALUE)

    @allure.step("Check if 'Отменить' button is displayed")
    def is_cancel_button_displayed(self):
        return self.is_element_displayed(self.CANCEL_BUTTON)

    @allure.step("Click 'Отменить' button")
    def click_cancel_button(self):
        self.click_element(self.CANCEL_BUTTON)
