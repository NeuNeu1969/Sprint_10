import allure

from data import OPTIMAL_MODE_NAME, FAST_MODE_NAME, CUSTOM_MODE_NAME, DURATION_PREFIX, TRANSPORT_TYPES_COUNT


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:

    @allure.title("Переключение на «Оптимальный» меняет активный таб")
    def test_optimal_mode_becomes_active(self, route_type_page):
        route_type_page.select_optimal_mode()

        assert route_type_page.get_active_mode() == OPTIMAL_MODE_NAME

    @allure.title("Переключение на «Быстрый» меняет активный таб")
    def test_fast_mode_becomes_active(self, route_type_page):
        route_type_page.select_optimal_mode()
        route_type_page.select_fast_mode()

        assert route_type_page.get_active_mode() == FAST_MODE_NAME

    @allure.title("При смене вида маршрута пересчитываются время и стоимость")
    def test_mode_switch_recalculates_result(self, route_type_page):
        route_type_page.select_optimal_mode()
        optimal = route_type_page.get_result_text()
        route_type_page.select_fast_mode()

        assert route_type_page.get_result_text() != optimal
        assert DURATION_PREFIX in route_type_page.get_result_duration()

    @allure.title("На виде «Свой» активны все типы передвижения")
    def test_custom_mode_enables_all_types(self, route_type_page):
        route_type_page.select_custom_mode()

        assert route_type_page.get_active_mode() == CUSTOM_MODE_NAME
        assert route_type_page.get_enabled_types_count() == TRANSPORT_TYPES_COUNT

    @allure.title("На виде «Быстрый» активна кнопка «Вызвать такси»")
    def test_fast_mode_call_taxi_button_enabled(self, route_type_page):
        route_type_page.select_fast_mode()

        assert route_type_page.is_call_taxi_button_enabled()

    @allure.title("Для типа «Драйв» активна кнопка «Забронировать»")
    def test_drive_type_book_button_enabled(self, route_type_page):
        route_type_page.select_custom_mode()
        route_type_page.select_drive_type()

        assert route_type_page.is_book_button_enabled()
