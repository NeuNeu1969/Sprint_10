from selenium.webdriver.common.by import By


class RouteTypeLocators:
    ROUTE_BLOCK = By.CSS_SELECTOR, ".type-picker.shown"
    RESULT_TEXT = By.CSS_SELECTOR, ".results-text .text"
    RESULT_DURATION = By.CSS_SELECTOR, ".results-text .duration"
    ACTIVE_MODE = By.CSS_SELECTOR, ".mode.active"
    OPTIMAL_MODE = By.XPATH, "//div[text()='Оптимальный']"
    FAST_MODE = By.XPATH, "//div[text()='Быстрый']"
    CUSTOM_MODE = By.XPATH, "//div[text()='Свой']"
    ENABLED_TYPES = By.CSS_SELECTOR, ".types-container .type:not(.disabled)"
    DRIVE_TYPE = By.CSS_SELECTOR, ".types-container .type.drive"
    CALL_TAXI_BUTTON = By.XPATH, "//button[text()='Вызвать такси']"
    BOOK_BUTTON = By.XPATH, "//button[text()='Забронировать']"
