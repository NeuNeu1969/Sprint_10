import allure

from locators.route_type_locators import RouteTypeLocators
from pages.base_page import BasePage


class RouteTypePage(BasePage):

    @allure.step("Проверить блок выбора маршрута")
    def is_route_block_displayed(self):
        return self.is_displayed(RouteTypeLocators.ROUTE_BLOCK)

    def get_result_text(self):
        return self.get_text(RouteTypeLocators.RESULT_TEXT)

    def get_result_duration(self):
        return self.get_text(RouteTypeLocators.RESULT_DURATION)

    def get_active_mode(self):
        return self.get_text(RouteTypeLocators.ACTIVE_MODE)

    @allure.step("Выбрать вид маршрута «Оптимальный»")
    def select_optimal_mode(self):
        self.click_element(RouteTypeLocators.OPTIMAL_MODE)

    @allure.step("Выбрать вид маршрута «Быстрый»")
    def select_fast_mode(self):
        self.click_element(RouteTypeLocators.FAST_MODE)

    @allure.step("Выбрать вид маршрута «Свой»")
    def select_custom_mode(self):
        self.click_element(RouteTypeLocators.CUSTOM_MODE)

    def get_enabled_types_count(self):
        return len(self.find_elements(RouteTypeLocators.ENABLED_TYPES))

    @allure.step("Выбрать тип передвижения «Драйв»")
    def select_drive_type(self):
        self.click_element(RouteTypeLocators.DRIVE_TYPE)

    def is_call_taxi_button_enabled(self):
        return self.is_enabled(RouteTypeLocators.CALL_TAXI_BUTTON)

    def is_book_button_enabled(self):
        return self.is_enabled(RouteTypeLocators.BOOK_BUTTON)

    @allure.step("Нажать «Вызвать такси»")
    def click_call_taxi_button(self):
        self.click_element(RouteTypeLocators.CALL_TAXI_BUTTON)
