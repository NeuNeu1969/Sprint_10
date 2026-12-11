from selenium.webdriver.common.by import By


class RouteFormLocators:
    FROM_INPUT = By.ID, "from"
    TO_INPUT = By.ID, "to"
    ROUTE_POINT = By.XPATH, "//ymaps[contains(@class, 'route-pin_state_expanded')]"
