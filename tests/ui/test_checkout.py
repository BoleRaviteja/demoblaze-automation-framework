import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.smoke
def test_complete_checkout_flow(inventory, page):
    inventory.open_product("Samsung galaxy s6")
    inventory.add_current_product_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    expect(cart.item_names).to_contain_text(["Samsung galaxy s6"])
    cart.checkout()

    checkout = CheckoutPage(page)
    checkout.fill_details("Ravi Bole", "India", "Bengaluru", "4111111111111111", "12", "2027")
    checkout.purchase()

    expect(checkout.success_message()).to_have_text("Thank you for your purchase!")


@pytest.mark.regression
@pytest.mark.parametrize(
    "name, country, city, card, month, year",
    [
        ("", "India", "Bengaluru", "4111111111111111", "12", "2027"),
    ],
)
def test_checkout_requires_all_details(inventory, page, name, country, city, card, month, year):
    inventory.open_product("Samsung galaxy s6")
    inventory.add_current_product_to_cart()
    inventory.open_cart()
    CartPage(page).checkout()

    checkout = CheckoutPage(page)
    checkout.fill_details(name, country, city, card, month, year)

    dialog_message = {}

    def handle_dialog(dialog):
        dialog_message["text"] = dialog.message
        dialog.accept()

    page.once("dialog", handle_dialog)
    checkout.purchase()

    assert "fill out" in dialog_message["text"]
