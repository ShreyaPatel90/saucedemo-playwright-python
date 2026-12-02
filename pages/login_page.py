
from playwright.sync_api import Page


class LoginPage:

    # Initialise the page object
    def __init__(self, page: Page):
        self.page = page

    # Login using the supplied credentials
    def login(self, username: str, password: str):

        self.page.locator('[data-test="username"]').fill(username)

        self.page.locator('[data-test="password"]').fill(password)

        self.page.locator('[data-test="login-button"]').click()
