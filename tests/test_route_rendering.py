import pytest
import allure


@allure.feature("Route Rendering")
@allure.story("Отрисовка маршрута")
class TestRouteRendering:

    @allure.title("Two route points are displayed on map when different addresses are entered")
    @allure.description("When two different predefined addresses are entered into 'Откуда' and 'Куда', "
                        "two points (start and end of the route) are shown on the map")
    def test_two_route_points_displayed(self, main_page_with_addresses):
        """
        Test that when two different addresses are entered,
        exactly two route points appear on the map
        """
        points_count = main_page_with_addresses.get_route_points_count()
        assert points_count == 2, f"Expected 2 route points, but found {points_count}"
