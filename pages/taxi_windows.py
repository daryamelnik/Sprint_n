from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage


class TaxiWaitingWindow(BasePage):
    # Window locators
    WAITING_WINDOW = (By.CLASS_NAME, "waiting-window")
    WINDOW_TITLE = (By.XPATH, "//div[contains(@class, 'waiting-window')]//div[contains(@class, 'title') and text()='Поиск машины']")
    COUNTDOWN_TIMER = (By.CLASS_NAME, "countdown-timer")

    # Button locators
    CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'waiting-window')]//button[text()='Отменить']")
    DETAILS_BUTTON = (By.XPATH, "//div[contains(@class, 'waiting-window')]//button[text()='Детали']")

    @allure.step("Check if waiting window is displayed")
    def is_waiting_window_displayed(self):
        return self.is_element_displayed(self.WAITING_WINDOW)

    @allure.step("Check if 'Поиск машины' title is displayed")
    def is_searching_title_displayed(self):
        return self.is_element_displayed(self.WINDOW_TITLE)

    @allure.step("Check if countdown timer is displayed")
    def is_countdown_timer_displayed(self):
        return self.is_element_displayed(self.COUNTDOWN_TIMER)

    @allure.step("Check if 'Отменить' button is displayed")
    def is_cancel_button_displayed(self):
        return self.is_element_displayed(self.CANCEL_BUTTON)

    @allure.step("Check if 'Детали' button is displayed")
    def is_details_button_displayed(self):
        return self.is_element_displayed(self.DETAILS_BUTTON)

    @allure.step("Wait for timer to finish (waiting window to disappear)")
    def wait_for_timer_finish(self, timeout=60):
        self.wait_for_element_invisible(self.WAITING_WINDOW, timeout)

    @allure.step("Click 'Детали' button in waiting window")
    def click_details_button(self):
        self.click_element(self.DETAILS_BUTTON)


class TaxiCompletedWindow(BasePage):
    # Window locators
    COMPLETED_WINDOW = (By.CLASS_NAME, "completed-window")
    WINDOW_TITLE = (By.CSS_SELECTOR, ".completed-window .title")
    CAR_NUMBER = (By.CLASS_NAME, "car-number")
    TARIFF_IMAGE = (By.CLASS_NAME, "tariff-image")

    # Driver info locators
    DRIVER_INFO_BLOCK = (By.CLASS_NAME, "driver-info")
    DRIVER_NAME = (By.CLASS_NAME, "driver-name")
    DRIVER_PHOTO = (By.CLASS_NAME, "driver-photo")
    DRIVER_RATING = (By.CLASS_NAME, "driver-rating")

    # Button locators
    CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'completed-window')]//button[text()='Отменить']")
    DETAILS_BUTTON = (By.XPATH, "//div[contains(@class, 'completed-window')]//button[text()='Детали']")

    @allure.step("Check if completed order window is displayed")
    def is_completed_window_displayed(self):
        return self.is_element_displayed(self.COMPLETED_WINDOW)

    @allure.step("Get window title text")
    def get_window_title(self):
        return self.get_element_text(self.WINDOW_TITLE)

    @allure.step("Check if window title contains minutes pattern")
    def is_title_contains_minutes_pattern(self):
        title = self.get_window_title()
        return "мин. и приедет >" in title

    @allure.step("Check if car number is displayed")
    def is_car_number_displayed(self):
        return self.is_element_displayed(self.CAR_NUMBER)

    @allure.step("Check if tariff image is displayed")
    def is_tariff_image_displayed(self):
        return self.is_element_displayed(self.TARIFF_IMAGE)

    @allure.step("Check if driver info block is displayed")
    def is_driver_info_displayed(self):
        return self.is_element_displayed(self.DRIVER_INFO_BLOCK)

    @allure.step("Check if driver name is displayed")
    def is_driver_name_displayed(self):
        return self.is_element_displayed(self.DRIVER_NAME)

    @allure.step("Check if driver photo is displayed")
    def is_driver_photo_displayed(self):
        return self.is_element_displayed(self.DRIVER_PHOTO)

    @allure.step("Check if driver rating is displayed")
    def is_driver_rating_displayed(self):
        return self.is_element_displayed(self.DRIVER_RATING)

    @allure.step("Check if 'Отменить' button is displayed")
    def is_cancel_button_displayed(self):
        return self.is_element_displayed(self.CANCEL_BUTTON)

    @allure.step("Check if 'Детали' button is displayed")
    def is_details_button_displayed(self):
        return self.is_element_displayed(self.DETAILS_BUTTON)

    @allure.step("Click 'Детали' button in completed window")
    def click_details_button(self):
        self.click_element(self.DETAILS_BUTTON)

    @allure.step("Click 'Отмена' button")
    def click_cancel_button(self):
        self.click_element(self.CANCEL_BUTTON)


class TaxiDetailsWindow(BasePage):
    # Details window locators
    DETAILS_WINDOW = (By.CLASS_NAME, "details-window")

    # Address locators
    PICKUP_ADDRESS = (By.XPATH, "//div[contains(text(), 'Адрес подачи')]/following-sibling::div")
    DESTINATION_ADDRESS = (By.XPATH, "//div[contains(text(), 'Адрес назначения')]/following-sibling::div")

    # Payment method locator
    PAYMENT_METHOD = (By.CLASS_NAME, "payment-method-value")

    # Info block locators
    INFO_BLOCK_TITLE = (By.XPATH, "//div[text()='Еще про поездку']")
    COST_VALUE = (By.XPATH, "//div[contains(text(), 'Стоимость')]/following-sibling::div")

    @allure.step("Check if details window is displayed")
    def is_details_window_displayed(self):
        return self.is_element_displayed(self.DETAILS_WINDOW)

    @allure.step("Get pickup address")
    def get_pickup_address(self):
        return self.get_element_text(self.PICKUP_ADDRESS)

    @allure.step("Get destination address")
    def get_destination_address(self):
        return self.get_element_text(self.DESTINATION_ADDRESS)

    @allure.step("Get cost value")
    def get_cost_value(self):
        return self.get_element_text(self.COST_VALUE)

    @allure.step("Check if 'Еще про поездку' title is displayed")
    def is_info_block_title_displayed(self):
        return self.is_element_displayed(self.INFO_BLOCK_TITLE)
