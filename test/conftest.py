import pytest
from selenium import webdriver

from pages.route_form_page import RouteFormPage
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
@pytest.fixture
def tariff_page(driver, route_type_page):
