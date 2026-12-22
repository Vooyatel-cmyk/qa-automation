import pytest

from pages.login_page import LoginPage

@pytest.mark.ui 
def test_successful_login(page):
    login_page = LoginPage(page).open_login()
    login_page.login("standard_user", "secret_sauce")
    assert page.url ==  "https://www.saucedemo.com/inventory.html"
    assert page.locator(".title").text_content() == "Products"

@pytest.mark.ui
def test_login_wrong_password(page):
    login_page = LoginPage(page).open_login()
    login_page.login("standard_user", "wrong_password")
    assert page.url == "https://www.saucedemo.com/"
    error_text = login_page.get_error_text()
    assert "Username and password do not match" in error_text