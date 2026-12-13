from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

    def fill_details(self, name: str, country: str, city: str, card: str,
                     month: str, year: str):
        self.page.locator("#name").fill(name)
        self.page.locator("#country").fill(country)
        self.page.locator("#city").fill(city)
        self.page.locator("#card").fill(card)
        self.page.locator("#month").fill(month)
        self.page.locator("#year").fill(year)

    def purchase(self):
        self.page.get_by_role("button", name="Purchase").click(force=True)

    def success_message(self):
        return self.page.locator(".sweet-alert h2")
