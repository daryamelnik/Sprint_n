import pytest
import allure
from data.texts import SAME_ADDRESS_ROUTE_TEXT


@allure.feature("Route Selection Block")
@allure.story("Отрисовка блока с выбором маршрута")
class TestRouteSelectionBlock:

    @allure.title("Route selection block is displayed for different addresses")
    @allure.description("When two different predefined addresses are entered into 'Откуда' and 'Куда', "
                        "a route selection block is displayed under the address fields")
    def test_route_block_displayed_for_different_addresses(self, main_page_with_addresses):
        """
        Test that route selection block is displayed when different addresses are entered
        """
        assert main_page_with_addresses.is_route_selection_block_displayed(), \
            "Route selection block should be displayed for different addresses"

    @pytest.mark.xfail(reason="bug: Expected text 'Авто Бесплатно В пути 0 мин.' not found in actual app for same address scenario")
    @allure.title("Route selection block shows 'Авто Бесплатно В пути 0 мин.' for same address")
    @allure.description("When the same address is entered in both 'Откуда' and 'Куда', "
                        "route selection block displays text 'Авто Бесплатно В пути 0 мин.'")
    def test_route_block_displayed_for_same_address(self, main_page_with_same_address):
        """
        Test that route selection block shows expected text when same address is used
        """
        assert main_page_with_same_address.is_route_selection_block_displayed(), \
            "Route selection block should be displayed even for same address"

        assert main_page_with_same_address.is_same_address_text_displayed(), \
            f"Expected text '{SAME_ADDRESS_ROUTE_TEXT}' should be displayed"
