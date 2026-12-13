from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto("/")

    def sign_up(self, user: str, pwd: str):
        self.page.locator("#signin2").click()
        self.page.locator("#sign-username").fill(user)
        self.page.locator("#sign-password").fill(pwd)

        with self.page.expect_event("dialog") as dialog_info:
            self.page.locator("button:has-text('Sign up')").click(force=True)
        dialog_info.value.accept()

    def login(self, user: str, pwd: str):
        self.page.locator("#login2").click()
        self.page.locator("#loginusername").fill(user)
        self.page.locator("#loginpassword").fill(pwd)
        self.page.locator("button:has-text('Log in')").click(force=True)

    def expect_logged_in(self):
        expect(self.page.locator("#logout2")).to_be_visible()
