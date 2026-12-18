import pytest
from selenium import webdriver

from data import ADDRESS_FROM, ADDRESS_TO
from pages.route_form_page import RouteFormPage
from pages.route_type_page import RouteTypePage
from pages.tariff_page import TariffPage
from urls import BASE_URL


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.set_window_size(1920, 1080)
    yield browser
    browser.quit()


@pytest.fixture
def main_page(driver):
    page = RouteFormPage(driver)
    page.open(BASE_URL)
    return page


@pytest.fixture
def route_type_page(driver, main_page):
    # Маршрут между двумя разными адресами построен
    main_page.set_addresses(ADDRESS_FROM, ADDRESS_TO)
    return RouteTypePage(driver)


@pytest.fixture
def tariff_page(driver, route_type_page):
    route_type_page.select_fast_mode()
    route_type_page.click_call_taxi_button()
    return TariffPage(driver)
