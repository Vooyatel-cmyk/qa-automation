class BasePage:
    def __init__(self, page) -> None:
        self.page = page

    def open(self, url):
        self.page.goto(url)

    def title(self):
        return self.page.title()