import pytest
import allure
from pages.taxi_order_page import TaxiOrderPage
from pages.taxi_windows import TaxiWaitingWindow, TaxiCompletedWindow, TaxiDetailsWindow
from data.addresses import ADDRESS_FROM, ADDRESS_TO


@allure.feature("Full Taxi Flow")
@allure.story("Сценарий заказа тарифа Такси")
class TestFullTaxiFlow:

    @pytest.mark.xfail(reason="bug: Requirements checkbox interaction issues - slider element not consistently clickable")
    @allure.title("Complete taxi ordering flow with 'Рабочий' tariff")
    @allure.description("Full scenario: select addresses, select 'Быстрый' route, "
                        "call taxi, select 'Рабочий' tariff, enable 'Столик для ноутбука', "
                        "order taxi, wait for search completion, verify completed order window, "
                        "check details, and cancel")
    def test_full_taxi_order_flow(self, driver, main_page_fast_route):
        """
        Test the complete taxi ordering flow from start to finish
        """
        # Click 'Вызвать такси'
        main_page_fast_route.click_call_taxi_button()

        # Initialize taxi order page
        taxi_order_page = TaxiOrderPage(driver)

        # Select 'Рабочий' tariff
        with allure.step("Select 'Рабочий' tariff"):
            taxi_order_page.select_tariff("Рабочий")

        # Enable 'Столик для ноутбука' requirement
        with allure.step("Enable 'Столик для ноутбука' requirement"):
            taxi_order_page.enable_laptop_table_requirement()

        # Get tariff cost before ordering
        initial_cost = taxi_order_page.get_tariff_cost()

        # Click 'Ввести номер и заказать'
        taxi_order_page.click_enter_number_and_order_button()

        # Initialize waiting window
        waiting_window = TaxiWaitingWindow(driver)

        # Verify waiting window elements
        with allure.step("Verify waiting window is displayed with all elements"):
            assert waiting_window.is_waiting_window_displayed(), \
                "Waiting window should be displayed"

            assert waiting_window.is_searching_title_displayed(), \
                "Title 'Поиск машины' should be displayed"

            assert waiting_window.is_countdown_timer_displayed(), \
                "Countdown timer should be displayed"

            assert waiting_window.is_cancel_button_displayed(), \
                "'Отменить' button should be displayed"

            assert waiting_window.is_details_button_displayed(), \
                "'Детали' button should be displayed"

        # Wait for search timer to finish
        with allure.step("Wait for search timer to finish"):
            waiting_window.wait_for_timer_finish(timeout=60)

        # Initialize completed window
        completed_window = TaxiCompletedWindow(driver)

        # Verify completed order window elements
        with allure.step("Verify completed order window is displayed with all elements"):
            assert completed_window.is_completed_window_displayed(), \
                "Completed order window should be displayed"

            assert completed_window.is_title_contains_minutes_pattern(), \
                "Window title should contain 'n мин. и приедет >' pattern"

            assert completed_window.is_car_number_displayed(), \
                "Car number should be displayed"

            assert completed_window.is_tariff_image_displayed(), \
                "Tariff image should be displayed"

            assert completed_window.is_driver_info_displayed(), \
                "Driver info block should be displayed"

            assert completed_window.is_driver_name_displayed(), \
                "Driver name should be displayed"

            assert completed_window.is_driver_photo_displayed(), \
                "Driver photo should be displayed"

            assert completed_window.is_driver_rating_displayed(), \
                "Driver rating should be displayed"

            assert completed_window.is_cancel_button_displayed(), \
                "'Отменить' button should be displayed"

            assert completed_window.is_details_button_displayed(), \
                "'Детали' button should be displayed"

        # Click 'Детали' button
        with allure.step("Click 'Детали' button in 'Еще про поездку' block"):
            completed_window.click_details_button()

        # Initialize details window
        details_window = TaxiDetailsWindow(driver)

        # Verify details window
        with allure.step("Verify details window displays correct information"):
            assert details_window.is_details_window_displayed(), \
                "Details window should be displayed"

            pickup_address = details_window.get_pickup_address()
            assert ADDRESS_FROM in pickup_address, \
                f"Pickup address should contain '{ADDRESS_FROM}', but got '{pickup_address}'"

            destination_address = details_window.get_destination_address()
            assert ADDRESS_TO in destination_address, \
                f"Destination address should contain '{ADDRESS_TO}', but got '{destination_address}'"

            cost_in_details = details_window.get_cost_value()
            assert initial_cost in cost_in_details or cost_in_details in initial_cost, \
                f"Cost in details ('{cost_in_details}') should match initial cost ('{initial_cost}')"

        # Click 'Отмена' button
        with allure.step("Click 'Отмена' button to close the window"):
            completed_window.click_cancel_button()

        # Verify window is closed
        with allure.step("Verify completed order window is closed"):
            assert not completed_window.is_completed_window_displayed(), \
                "Completed order window should be closed after clicking 'Отмена'"
