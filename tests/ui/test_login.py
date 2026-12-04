import json
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def load_test_data():
    with open("data/usuarios.json", "r", encoding="utf-8") as f:
        return json.load(f)

DATA = load_test_data()

@pytest.mark.ui
def test_login_exitoso(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login(
        DATA["valid_user"]["username"],
        DATA["valid_user"]["password"]
    )

    assert "/inventory.html" in inventory_page.get_current_url()
    assert inventory_page.get_logo_text() == "Swag Labs"
    assert inventory_page.get_page_title() == "Products"

@pytest.mark.ui
@pytest.mark.parametrize("user_case", DATA["invalid_users"])
def test_login_invalido(driver, user_case):
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login(user_case["username"], user_case["password"])

    assert user_case["expected_error"] in login_page.get_error_message()