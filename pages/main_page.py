from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage


class MainPage(BasePage):
    # Address input locators
    FROM_FIELD = (By.ID, "from")
    TO_FIELD = (By.ID, "to")

    # Map locators
    MAP_CONTAINER = (By.ID, "map")
    ROUTE_POINTS = (By.CSS_SELECTOR, "ymaps[class*='placemark-overlay']")

    # Route selection block locators
    ROUTE_SELECTION_BLOCK = (By.XPATH, "//div[contains(@class, 'mode')]")
    ROUTE_TYPE_OPTIMAL = (By.XPATH, "//div[contains(concat(' ', @class, ' '), ' mode ') and text()='Оптимальный']")
    ROUTE_TYPE_FAST = (By.XPATH, "//div[contains(concat(' ', @class, ' '), ' mode ') and text()='Быстрый']")
    ROUTE_TYPE_CUSTOM = (By.XPATH, "//div[contains(concat(' ', @class, ' '), ' mode ') and text()='Свой']")

    ACTIVE_ROUTE_TAB = (By.CSS_SELECTOR, ".mode.active")

    # Movement types locators
    MOVEMENT_TYPE_CAR = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Машина']")
    MOVEMENT_TYPE_WALK = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Пешком']")
    MOVEMENT_TYPE_TAXI = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Такси']")
    MOVEMENT_TYPE_BICYCLE = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Велосипед']")
    MOVEMENT_TYPE_SCOOTER = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Самокат']")
    MOVEMENT_TYPE_DRIVE = (By.XPATH, "//div[contains(@class, 'movement-type')]//div[text()='Драйв']")

    ACTIVE_MOVEMENT_TYPES = (By.CSS_SELECTOR, ".movement-type:not(.disabled)")

    # Info block locators
    INFO_BLOCK = (By.XPATH, "//div[contains(@class, 'duration') or contains(@class, 'text')]")
    ROUTE_TIME = (By.CLASS_NAME, "duration")
    ROUTE_COST = (By.CSS_SELECTOR, "div.text")

    # Button locators
    CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and contains(text(), 'Вызвать такси')]")
    BOOK_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and contains(text(), 'Забронировать')]")

    # Same address route text
    SAME_ADDRESS_TEXT = (By.XPATH, "//div[contains(text(), 'Авто Бесплатно В пути 0 мин.')]")

    @allure.step("Enter 'from' address: {address}")
    def enter_from_address(self, address):
        self.enter_text(self.FROM_FIELD, address)

    @allure.step("Enter 'to' address: {address}")
    def enter_to_address(self, address):
        self.enter_text(self.TO_FIELD, address)

    @allure.step("Enter addresses - From: {from_address}, To: {to_address}")
    def enter_addresses(self, from_address, to_address):
        self.enter_from_address(from_address)
        self.enter_to_address(to_address)

    @allure.step("Get number of route points on map")
    def get_route_points_count(self):
        points = self.get_elements(self.ROUTE_POINTS)
        return len(points)

    @allure.step("Check if route selection block is displayed")
    def is_route_selection_block_displayed(self):
        return self.is_element_displayed(self.ROUTE_SELECTION_BLOCK)

    @allure.step("Check if same address text is displayed")
    def is_same_address_text_displayed(self):
        return self.is_element_displayed(self.SAME_ADDRESS_TEXT)

    @allure.step("Select route type: Оптимальный")
    def select_optimal_route(self):
        self.click_element(self.ROUTE_TYPE_OPTIMAL)

    @allure.step("Select route type: Быстрый")
    def select_fast_route(self):
        self.click_element(self.ROUTE_TYPE_FAST)

    @allure.step("Select route type: Свой")
    def select_custom_route(self):
        self.click_element(self.ROUTE_TYPE_CUSTOM)

    @allure.step("Get active route type text")
    def get_active_route_type_text(self):
        return self.get_element_text(self.ACTIVE_ROUTE_TAB)

    @allure.step("Get route time")
    def get_route_time(self):
        return self.get_element_text(self.ROUTE_TIME)

    @allure.step("Get route cost")
    def get_route_cost(self):
        return self.get_element_text(self.ROUTE_COST)

    @allure.step("Select movement type: Драйв")
    def select_drive_movement_type(self):
        self.click_element(self.MOVEMENT_TYPE_DRIVE)

    @allure.step("Select movement type: Такси")
    def select_taxi_movement_type(self):
        self.click_element(self.MOVEMENT_TYPE_TAXI)

    @allure.step("Get count of active movement types")
    def get_active_movement_types_count(self):
        elements = self.get_elements(self.ACTIVE_MOVEMENT_TYPES)
        return len(elements)

    @allure.step("Check if 'Вызвать такси' button is enabled")
    def is_call_taxi_button_enabled(self):
        element = self.wait_for_element_visible(self.CALL_TAXI_BUTTON)
        return element.is_enabled()

    @allure.step("Check if 'Забронировать' button is enabled")
    def is_book_button_enabled(self):
        element = self.wait_for_element_visible(self.BOOK_BUTTON)
        return element.is_enabled()

    @allure.step("Click 'Вызвать такси' button")
    def click_call_taxi_button(self):
        self.click_element(self.CALL_TAXI_BUTTON)

    @allure.step("Click 'Забронировать' button")
    def click_book_button(self):
        self.click_element(self.BOOK_BUTTON)
