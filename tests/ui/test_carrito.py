import json
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

with open("data/usuarios.json", "r", encoding="utf-8") as f:
    VALID_USER = json.load(f)["valid_user"]

@pytest.mark.ui
def test_agregar_producto_al_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    login_page.load()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    primer_producto_nombre = inventory_page.add_first_product_to_cart()
    assert inventory_page.get_cart_badge_count() == "1"

    inventory_page.go_to_cart()

    producto_en_carrito = cart_page.get_first_cart_item_name()
    assert producto_en_carrito == primer_producto_nombre
    assert cart_page.is_checkout_visible()