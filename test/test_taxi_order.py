import allure

from data import ORDER_TARIFF, SEARCH_TITLE, ARRIVAL_TITLE_PART, TRIP_COST_TEXT
from pages.order_page import OrderPage


@allure.feature("Полный сценарий заказа такси")
class TestTaxiOrder:

    @allure.title("После заказа появляется окно поиска машины")
    def test_order_shows_search_window(self, driver, tariff_page):
        tariff_page.select_tariff(ORDER_TARIFF)
        tariff_page.enable_laptop_table()
        tariff_page.click_order_button()
        order_page = OrderPage(driver)

        assert order_page.get_title() == SEARCH_TITLE
        assert order_page.is_timer_displayed()
        assert order_page.is_cancel_button_displayed()
        assert order_page.is_details_button_displayed()

    @allure.title("После поиска отображается окно совершённого заказа")
    def test_order_shows_driver_window(self, driver, tariff_page):
        tariff_page.select_tariff(ORDER_TARIFF)
        tariff_page.enable_laptop_table()
        tariff_page.click_order_button()
        order_page = OrderPage(driver)
        order_page.wait_for_driver()

        assert ARRIVAL_TITLE_PART in order_page.get_title()
        assert order_page.is_car_number_displayed()
        assert order_page.is_car_image_displayed()
        assert order_page.is_driver_name_displayed()
        assert order_page.is_driver_photo_displayed()
        assert order_page.is_driver_rating_displayed()
        assert order_page.is_cancel_button_displayed()
        assert order_page.is_details_button_displayed()

    @allure.title("В деталях указана стоимость выбранного тарифа")
    def test_order_details_show_tariff_price(self, driver, tariff_page):
        tariff_page.select_tariff(ORDER_TARIFF)
        price = tariff_page.get_active_tariff_price()
        tariff_page.enable_laptop_table()
        tariff_page.click_order_button()
        order_page = OrderPage(driver)
        order_page.wait_for_driver()
        order_page.click_details_button()

        assert order_page.get_trip_cost() == TRIP_COST_TEXT.format(price)

    @allure.title("Кнопка «Отменить» закрывает окно заказа")
    def test_cancel_closes_order_window(self, driver, tariff_page):
        tariff_page.select_tariff(ORDER_TARIFF)
        tariff_page.enable_laptop_table()
        tariff_page.click_order_button()
        order_page = OrderPage(driver)
        order_page.wait_for_driver()
        order_page.click_cancel_button()

        assert order_page.is_order_window_closed()
