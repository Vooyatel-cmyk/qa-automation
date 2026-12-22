from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"

    def __init__(self, page) -> None:
        super().__init__(page)
        self.username = page.locator("[data-test='username']")
        self.password = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def open_login(self):
        self.open(self.URL)
        return self

    def login(self, user, password):
        self.username.fill(user)
        self.password.fill(password)
        self.login_button.click()
        return self

    def get_error_text(self):
        return self.error_message.text_content()