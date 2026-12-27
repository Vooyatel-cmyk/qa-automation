import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage


@pytest.mark.ui
def test_add_to_cart_and_view(page: Page) -> None:
    inventory_page = LoginPage(page).open_login().login("standard_user", "secret_sauce")
    cart_page = inventory_page.add_to_cart("sauce-labs-backpack").open_cart()
    assert page.url == cart_page.URL
    assert "Sauce Labs Backpack" in cart_page.get_item_names()
