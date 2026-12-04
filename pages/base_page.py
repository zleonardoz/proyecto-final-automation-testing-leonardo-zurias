from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)

    def open_url(self, url: str):
        self.logger.info(f"Navegando a: {url}")
        self.driver.get(url)

    def find_element(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator: tuple):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: tuple):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.logger.info(f"Haciendo clic en elemento: {locator}")
        element.click()

    def type_text(self, locator: tuple, text: str):
        element = self.find_element(locator)
        element.clear()
        self.logger.info(f"Escribiendo '{text}' en: {locator}")
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        text = self.find_element(locator).text
        self.logger.info(f"Texto obtenido '{text}' de: {locator}")
        return text

    def is_displayed(self, locator: tuple) -> bool:
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title