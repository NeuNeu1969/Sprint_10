import allure

from locators.order_locators import OrderLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    def get_title(self):
        return self.get_text(OrderLocators.TITLE)

    def is_timer_displayed(self):
        return self.is_displayed(OrderLocators.TIMER)

    def is_cancel_button_displayed(self):
        return self.is_displayed(OrderLocators.CANCEL_BUTTON)

    def is_details_button_displayed(self):
        return self.is_displayed(OrderLocators.DETAILS_BUTTON)

    @allure.step("Дождаться окончания поиска машины")
    def wait_for_driver(self):
        self.find_element(OrderLocators.CAR_NUMBER, timeout=60)

    def is_car_number_displayed(self):
        return self.is_displayed(OrderLocators.CAR_NUMBER)

    def is_car_image_displayed(self):
        return self.is_displayed(OrderLocators.CAR_IMAGE)

    def is_driver_name_displayed(self):
        return self.is_displayed(OrderLocators.DRIVER_NAME)

    def is_driver_photo_displayed(self):
        return self.is_displayed(OrderLocators.DRIVER_PHOTO)

    def is_driver_rating_displayed(self):
        return self.is_displayed(OrderLocators.DRIVER_RATING)

    @allure.step("Нажать «Детали»")
    def click_details_button(self):
        self.click_element(OrderLocators.DETAILS_BUTTON)

    def get_trip_cost(self):
        return self.get_text(OrderLocators.TRIP_COST)

    @allure.step("Нажать «Отменить»")
    def click_cancel_button(self):
        self.click_element(OrderLocators.CANCEL_BUTTON)

    def is_order_window_closed(self):
        return self.is_hidden(OrderLocators.ORDER_WINDOW)
