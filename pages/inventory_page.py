from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator("#tbodyid .card")
        self.names = page.locator("#tbodyid .card-title a")
        self.prices = page.locator("#tbodyid .card-block h5")

    def open(self):
        self.page.goto("/")

    def filter_category(self, category: str):
        self.page.get_by_role("link", name=category, exact=True).click()

    def open_product(self, product_name: str):
        self.page.locator("#tbodyid .card-title a", has_text=product_name).click()

    def add_current_product_to_cart(self):
        with self.page.expect_event("dialog") as dialog_info:
            self.page.locator("a.btn-success").click()
        dialog_info.value.accept()

    def open_cart(self):
        self.page.locator("#cartur").click()
