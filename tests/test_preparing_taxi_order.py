import pytest
import allure
from data.texts import ROUTE_TYPES


@allure.feature("Preparing Taxi Order")
@allure.story("Подготовка к заказу такси")
class TestPreparingTaxiOrder:

    @allure.title("Switching between 'Оптимальный' and 'Быстрый' route types changes active tab and recalculates cost/time")
    @allure.description("When switching between route types 'Оптимальный' and 'Быстрый', "
                        "the active tab changes and time/cost are recalculated")
    def test_switch_optimal_and_fast_route_types(self, main_page_with_addresses):
        """
        Test that switching between 'Оптимальный' and 'Быстрый' changes active tab
        and recalculates time and cost
        """
        # Select Оптимальный and get initial values
        main_page_with_addresses.select_optimal_route()
        active_tab_1 = main_page_with_addresses.get_active_route_type_text()
        assert ROUTE_TYPES["optimal"] in active_tab_1, \
            f"Expected '{ROUTE_TYPES['optimal']}' to be active"

        time_1 = main_page_with_addresses.get_route_time()
        cost_1 = main_page_with_addresses.get_route_cost()

        # Switch to Быстрый
        main_page_with_addresses.select_fast_route()
        active_tab_2 = main_page_with_addresses.get_active_route_type_text()
        assert ROUTE_TYPES["fast"] in active_tab_2, \
            f"Expected '{ROUTE_TYPES['fast']}' to be active"

        time_2 = main_page_with_addresses.get_route_time()
        cost_2 = main_page_with_addresses.get_route_cost()

        # Verify that values changed
        assert time_1 != time_2 or cost_1 != cost_2, \
            "Time or cost should change when switching between route types"

    @pytest.mark.xfail(reason="bug: Movement types (Машина, Пешком, Такси, etc.) not implemented in this version of the app")
    @allure.title("Switching to 'Свой' route type activates movement types")
    @allure.description("When switching to route type 'Свой', movement types become active: "
                        "Машина, Пешком, Такси, Велосипед, Самокат, Драйв")
    def test_custom_route_type_activates_movement_types(self, main_page_with_addresses):
        """
        Test that selecting 'Свой' route type activates all movement types
        """
        main_page_with_addresses.select_custom_route()

        active_tab = main_page_with_addresses.get_active_route_type_text()
        assert ROUTE_TYPES["custom"] in active_tab, \
            f"Expected '{ROUTE_TYPES['custom']}' to be active"

        # Check that 6 movement types are active
        active_movement_count = main_page_with_addresses.get_active_movement_types_count()
        assert active_movement_count == 6, \
            f"Expected 6 active movement types, but found {active_movement_count}"

    @allure.title("'Вызвать такси' button is enabled for 'Быстрый' route type")
    @allure.description("For route type 'Быстрый', button 'Вызвать такси' is enabled")
    def test_call_taxi_button_enabled_for_fast_route(self, main_page_with_addresses):
        """
        Test that 'Вызвать такси' button is enabled when 'Быстрый' route is selected
        """
        main_page_with_addresses.select_fast_route()

        assert main_page_with_addresses.is_call_taxi_button_enabled(), \
            "'Вызвать такси' button should be enabled for 'Быстрый' route type"

    @pytest.mark.xfail(reason="bug: Drive (Драйв) movement type not implemented in this version of the app")
    @allure.title("'Забронировать' button is enabled for 'Свой' route type with 'Драйв' movement type")
    @allure.description("For route type 'Свой' and movement type 'Драйв', button 'Забронировать' is enabled")
    def test_book_button_enabled_for_drive_movement(self, main_page_with_addresses):
        """
        Test that 'Забронировать' button is enabled when 'Свой' route
        with 'Драйв' movement type is selected
        """
        main_page_with_addresses.select_custom_route()
        main_page_with_addresses.select_drive_movement_type()

        assert main_page_with_addresses.is_book_button_enabled(), \
            "'Забронировать' button should be enabled for 'Драйв' movement type"
