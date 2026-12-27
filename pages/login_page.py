from __future__ import annotations

from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage

if TYPE_CHECKING:
    from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username: Locator = page.locator("[data-test='username']")
        self.password: Locator = page.locator("[data-test='password']")
        self.login_button: Locator = page.locator("[data-test='login-button']")
        self.error_message: Locator = page.locator("[data-test='error']")

    def open_login(self) -> LoginPage:
        """Открываает стриницу логина"""
        self.open(self.URL)
        return self

    def login(self, user: str, password: str) -> InventoryPage:
        from pages.inventory_page import InventoryPage
        self.username.fill(user)
        self.password.fill(password)
        self.login_button.click()
        expect(self.page).to_have_url(InventoryPage.URL)
        return InventoryPage(self.page)

    def get_error_text(self) -> str:
        """Возращает тект ошибки"""
        text = self.error_message.text_content()
        assert text is not None, "у элемента нет текста"
        return text