import allure

from locators.route_form_locators import RouteFormLocators
from pages.base_page import BasePage


class RouteFormPage(BasePage):

    @allure.step("Ввести адреса: откуда {address_from}, куда {address_to}")
    def set_addresses(self, address_from, address_to):
        self.set_text(RouteFormLocators.FROM_INPUT, address_from)
        self.set_text(RouteFormLocators.TO_INPUT, address_to)

    @allure.step("Посчитать точки маршрута на карте")
    def get_route_points_count(self):
        return len(self.find_elements(RouteFormLocators.ROUTE_POINT))
