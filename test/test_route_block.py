import allure

from data import ADDRESS_FROM, SAME_ADDRESS_TEXT, SAME_ADDRESS_DURATION
from pages.route_type_page import RouteTypePage


@allure.feature("Блок с выбором маршрута")
class TestRouteBlock:

    @allure.title("При разных адресах отображается блок выбора маршрута")
    def test_different_addresses_shows_route_block(self, route_type_page):
        assert route_type_page.is_route_block_displayed()

    @allure.title("При одинаковых адресах блок показывает бесплатный маршрут за 0 минут")
    def test_same_addresses_shows_free_route(self, driver, main_page):
        main_page.set_addresses(ADDRESS_FROM, ADDRESS_FROM)
        route_type_page = RouteTypePage(driver)

        assert route_type_page.get_result_text() == SAME_ADDRESS_TEXT
        assert route_type_page.get_result_duration() == SAME_ADDRESS_DURATION
