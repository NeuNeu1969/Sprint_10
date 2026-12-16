import allure
import pytest

from data import TARIFF_NAMES, TARIFF_DESCRIPTIONS


@allure.feature("Заказ тарифа Такси")
class TestTaxiTariffs:

    @allure.title("Форма заказа содержит 6 тарифов по ТЗ")
    def test_order_form_shows_all_tariffs(self, tariff_page):
        assert tariff_page.get_tariff_names() == TARIFF_NAMES

    @allure.title("Активен только один тариф")
    def test_order_form_has_one_active_tariff(self, tariff_page):
        assert tariff_page.get_active_tariffs_count() == 1

    @allure.title("Описание тарифа {name} соответствует ТЗ")
    @pytest.mark.parametrize("name", [
        "Рабочий",
        pytest.param("Сонный", marks=pytest.mark.xfail(reason="Баг: описание от тарифа «Разговорчивый»")),
        "Отпускной",
        pytest.param("Разговорчивый", marks=pytest.mark.xfail(reason="Баг: описание от тарифа «Сонный»")),
        "Утешительный",
        "Глянцевый",
    ])
    def test_tariff_description_matches_requirements(self, tariff_page, name):
        tariff_page.select_tariff(name)
        tariff_page.hover_info_button(name)

        assert tariff_page.get_description(name) == TARIFF_DESCRIPTIONS[name]

    @allure.title("Под тарифами отображаются поля заказа")
    def test_order_fields_are_displayed(self, tariff_page):
        assert tariff_page.is_phone_field_displayed()
        assert tariff_page.is_payment_field_displayed()
        assert tariff_page.is_comment_field_displayed()
        assert tariff_page.is_requirements_displayed()
