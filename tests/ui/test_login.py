import uuid

import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_login(page: Page):
    login = LoginPage(page)
    login.open()

    username = f"qa_{uuid.uuid4().hex[:10]}"
    password = "Test@123"
    login.sign_up(username, password)
    login.login(username, password)

    login.expect_logged_in()


@pytest.mark.regression
def test_invalid_login(page: Page):
    login = LoginPage(page)
    login.open()

    dialog_message = {}

    def handle_dialog(dialog):
        dialog_message["text"] = dialog.message
        dialog.accept()

    page.once("dialog", handle_dialog)
    login.login("", "Test@123")

    assert "Please fill out Username and Password" in dialog_message["text"]
