import json
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

with open("data/usuarios.json", "r", encoding="utf-8") as f:
    VALID_USER = json.load(f)["valid_user"]

@pytest.mark.ui
def test_inventory(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    assert inventory_page.get_title() == "Swag Labs"
    assert inventory_page.get_products_count() > 0

    nombre_producto, precio_producto = inventory_page.get_first_product_info()
    assert nombre_producto == "Sauce Labs Backpack"
    assert precio_producto == "$29.99"

    assert inventory_page.is_burger_menu_visible()
    assert inventory_page.is_sort_filter_visible()