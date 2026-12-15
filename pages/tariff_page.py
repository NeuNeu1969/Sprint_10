import allure

from locators.tariff_locators import TariffLocators
from pages.base_page import BasePage


class TariffPage(BasePage):

    def format_locator(self, locator, value):
        by, path = locator
        return by, path.format(value)

    def get_tariff_names(self):
        return [element.text for element in self.find_elements(TariffLocators.TARIFF_TITLES)]

    def get_active_tariffs_count(self):
        return len(self.find_elements(TariffLocators.ACTIVE_TARIFFS))

    @allure.step("Выбрать тариф {name}")
    def select_tariff(self, name):
        self.click_element(self.format_locator(TariffLocators.TARIFF_CARD, name))

    @allure.step("Навести курсор на иконку i тарифа {name}")
    def hover_info_button(self, name):
        self.hover(self.format_locator(TariffLocators.INFO_BUTTON, name))

    def get_description(self, name):
        return self.get_text(self.format_locator(TariffLocators.DESCRIPTION, name))

    def is_phone_field_displayed(self):
        return self.is_displayed(TariffLocators.PHONE_FIELD)

    def is_payment_field_displayed(self):
        return self.is_displayed(TariffLocators.PAYMENT_FIELD)

    def is_comment_field_displayed(self):
        return self.is_displayed(TariffLocators.COMMENT_FIELD)

    def is_requirements_displayed(self):
        return self.is_displayed(TariffLocators.REQUIREMENTS_HEADER)

    def get_active_tariff_price(self):
        # Только число, без знака рубля
        return self.get_text(TariffLocators.ACTIVE_TARIFF_PRICE).split()[0]

    @allure.step("Включить «Столик для ноутбука»")
    def enable_laptop_table(self):
        self.click_element(TariffLocators.REQUIREMENTS_HEADER)
        self.click_element(TariffLocators.LAPTOP_TABLE_SWITCH)

    def is_laptop_table_enabled(self):
        return self.is_selected(TariffLocators.LAPTOP_TABLE_CHECKBOX)

    @allure.step("Нажать «Ввести номер и заказать»")
    def click_order_button(self):
        self.click_element(TariffLocators.ORDER_BUTTON)
