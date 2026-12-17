from selenium.webdriver.common.by import By


class OrderLocators:
    ORDER_WINDOW = By.CSS_SELECTOR, ".order.shown .order-body"
    TITLE = By.CSS_SELECTOR, ".order-header-title"
    TIMER = By.CSS_SELECTOR, ".order-header-time"
    CANCEL_BUTTON = By.XPATH, "//div[div[text()='Отменить']]/button"
    DETAILS_BUTTON = By.XPATH, "//div[div[text()='Детали']]/button"
    CAR_NUMBER = By.CSS_SELECTOR, ".order-number .number"
    CAR_IMAGE = By.CSS_SELECTOR, ".order-number img"
    DRIVER_RATING = By.CSS_SELECTOR, ".order-btn-rating"
    DRIVER_PHOTO = By.XPATH, "//div[@class='order-btn-rating']/following-sibling::img"
    DRIVER_NAME = By.XPATH, "//div[div[@class='order-btn-rating']]/following-sibling::div"
    TRIP_COST = By.XPATH, "//div[text()='Еще про поездку']/following-sibling::div"
