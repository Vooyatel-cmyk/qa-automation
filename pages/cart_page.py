
from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.items: Locator = page.locator("[data-test='inventory-item']")

    def get_item_names(self) -> list[str]:
        expect(self.items).to_have_count(1) 
        names: list[str] = []
        for item in self.items.all():
            text = item.locator("[data-test='inventory-item-name']").text_content()
            assert text is not None
            names.append(text)
        return names