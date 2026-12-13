import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage


@pytest.mark.regression
def test_products_are_listed(inventory):
    expect(inventory.items.first).to_be_visible()
    assert inventory.items.count() >= 9


@pytest.mark.regression
def test_phone_category_lists_products(inventory):
    inventory.filter_category("Phones")
    expect(inventory.items.first).to_be_visible()
    assert inventory.items.count() > 0


@pytest.mark.regression
def test_laptop_category_lists_products(inventory):
    inventory.filter_category("Laptops")
    expect(inventory.items.first).to_be_visible()
    assert inventory.items.count() > 0


@pytest.mark.smoke
def test_add_and_remove_item_updates_cart(inventory, page):
    inventory.open_product("Samsung galaxy s6")
    inventory.add_current_product_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    expect(cart.item_names).to_contain_text(["Samsung galaxy s6"])

    cart.delete_item()
    expect(cart.item_names).to_have_count(0)
