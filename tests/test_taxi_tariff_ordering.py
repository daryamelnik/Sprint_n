import pytest
import allure
from pages.taxi_order_page import TaxiOrderPage
from data.tariffs import TAXI_TARIFFS, TAXI_TARIFF_NAMES


@allure.feature("Taxi Tariff Ordering")
@allure.story("Заказ тарифа Такси")
class TestTaxiTariffOrdering:

    @pytest.fixture
    def taxi_order_page(self, driver, main_page_fast_route):
        """
        Fixture that opens taxi order form
        """
        main_page_fast_route.click_call_taxi_button()
        return TaxiOrderPage(driver)

    @allure.title("Taxi order form displays all 6 tariffs with one active by default")
    @allure.description("When clicking 'Вызвать такси', taxi order form opens "
                        "with all 6 tariffs according to specification; one tariff is active by default")
    def test_taxi_order_form_displays_all_tariffs(self, taxi_order_page):
        """
        Test that taxi order form is displayed with 6 tariffs and one is active
        """
        assert taxi_order_page.is_taxi_order_form_displayed(), \
            "Taxi order form should be displayed"

        tariffs_count = taxi_order_page.get_tariffs_count()
        assert tariffs_count == 6, \
            f"Expected 6 tariffs, but found {tariffs_count}"

        assert taxi_order_page.has_active_tariff(), \
            "One tariff should be active by default"

    @pytest.mark.xfail(reason="bug: Info icons for tariffs 2-6 are not visible until hover, causing ElementNotInteractableException. Only 'Рабочий' tariff's info icon is visible by default.")
    @allure.title("Hovering over tariff info icon displays correct tooltip")
    @allure.description("Hovering over the 'i' icon in the top-right corner of each tariff "
                        "displays tooltip with tariff description matching the specification")
    @pytest.mark.parametrize("tariff_name", TAXI_TARIFF_NAMES)
    def test_tariff_tooltip_displays_correct_description(self, taxi_order_page, tariff_name):
        """
        Test that hovering over each tariff's info icon displays correct tooltip
        """
        expected_description = TAXI_TARIFFS[tariff_name]

        taxi_order_page.hover_over_tariff_info_icon(tariff_name)

        assert taxi_order_page.is_tooltip_displayed(), \
            f"Tooltip should be displayed for tariff '{tariff_name}'"

        tooltip_text = taxi_order_page.get_tooltip_text()
        assert expected_description in tooltip_text, \
            f"Expected tooltip to contain '{expected_description}', but got '{tooltip_text}'"

    @allure.title("Taxi order form displays all required fields")
    @allure.description("Under tariffs, the block with fields is visible: "
                        "Телефон, Способ оплаты, Комментарий водителю, Требования к заказу")
    def test_taxi_order_form_displays_all_fields(self, taxi_order_page):
        """
        Test that all required fields are displayed in taxi order form
        """
        assert taxi_order_page.is_phone_field_displayed(), \
            "Phone field should be displayed"

        assert taxi_order_page.is_payment_method_field_displayed(), \
            "Payment method field should be displayed"

        assert taxi_order_page.is_driver_comment_field_displayed(), \
            "Driver comment field should be displayed"

        assert taxi_order_page.is_order_requirements_displayed(), \
            "Order requirements section should be displayed"
