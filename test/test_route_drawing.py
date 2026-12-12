import allure

from data import ADDRESS_FROM, ADDRESS_TO, ROUTE_POINTS_COUNT


@allure.feature("Отрисовка маршрута")
class TestRouteDrawing:

    @allure.title("На карте отображаются точки начала и конца маршрута")
    def test_two_addresses_shows_two_route_points(self, main_page):
        main_page.set_addresses(ADDRESS_FROM, ADDRESS_TO)

        assert main_page.get_route_points_count() == ROUTE_POINTS_COUNT
