from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.item_names = page.locator("#tbodyid tr td:nth-child(2)")
        self.delete_links = page.locator("#tbodyid tr td:nth-child(4) a")

    def checkout(self):
        self.page.get_by_role("button", name="Place Order").click()

    def delete_item(self, index: int = 0):
        self.delete_links.nth(index).click()
