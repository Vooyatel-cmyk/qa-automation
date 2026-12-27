from __future__ import annotations

from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage

if TYPE_CHECKING:
    from pages.cart_page import CartPage


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_link: Locator = page.locator("[data-test='shopping-cart-link']")


    def add_to_cart(self, slug: str) -> InventoryPage:
        self.page.locator(f'[data-test="add-to-cart-{slug}"]').click()
        return self

    def open_cart(self) -> CartPage:
        from pages.cart_page import CartPage
        self.cart_link.click()
        expect(self.page).to_have_url(CartPage.URL)
        return CartPage(self.page)