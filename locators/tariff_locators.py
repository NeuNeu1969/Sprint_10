from selenium.webdriver.common.by import By


class TariffLocators:
    TARIFF_TITLES = By.CSS_SELECTOR, ".tcard-title"
    ACTIVE_TARIFFS = By.CSS_SELECTOR, ".tcard.active"
    ACTIVE_TARIFF_PRICE = By.CSS_SELECTOR, ".tcard.active .tcard-price"
    TARIFF_CARD = By.XPATH, "//div[div[@class='tcard-title' and text()='{}']]"
    INFO_BUTTON = By.XPATH, "//div[div[@class='tcard-title' and text()='{}']]/button"
    DESCRIPTION = By.XPATH, "//div[div[@class='tcard-title' and text()='{}']]//div[@class='i-dPrefix']"
    PHONE_FIELD = By.CSS_SELECTOR, ".np-button"
    PAYMENT_FIELD = By.CSS_SELECTOR, ".pp-button"
    COMMENT_FIELD = By.ID, "comment"
    REQUIREMENTS_HEADER = By.CSS_SELECTOR, ".reqs-header"
    LAPTOP_TABLE_SWITCH = By.XPATH, "//div[text()='Столик для ноутбука']/following-sibling::div//span"
    LAPTOP_TABLE_CHECKBOX = By.XPATH, "//div[text()='Столик для ноутбука']/following-sibling::div//input"
    ORDER_BUTTON = By.CSS_SELECTOR, ".smart-button"
