from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    # Localizadores
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_first_cart_item_name(self) -> str:
        return self.get_text(self.CART_ITEM_NAME)

    def is_checkout_visible(self) -> bool:
        return self.is_displayed(self.CHECKOUT_BUTTON)