from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Localizadores
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    FIRST_ADD_BUTTON = (By.CSS_SELECTOR, ".inventory_item button")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def get_logo_text(self) -> str:
        return self.get_text(self.APP_LOGO)

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_products_count(self) -> int:
        return len(self.find_elements(self.INVENTORY_ITEMS))

    def get_first_product_info(self) -> tuple[str, str]:
        first_item = self.find_elements(self.INVENTORY_ITEMS)[0]
        name = first_item.find_element(*self.ITEM_NAME).text
        price = first_item.find_element(*self.ITEM_PRICE).text
        return name, price

    def is_burger_menu_visible(self) -> bool:
        return self.is_displayed(self.BURGER_MENU)

    def is_sort_filter_visible(self) -> bool:
        return self.is_displayed(self.SORT_DROPDOWN)

    def add_first_product_to_cart(self) -> str:
        first_name, _ = self.get_first_product_info()
        self.click(self.FIRST_ADD_BUTTON)
        return first_name

    def get_cart_badge_count(self) -> str:
        return self.get_text(self.CART_BADGE)

    def go_to_cart(self):
        self.click(self.CART_LINK)