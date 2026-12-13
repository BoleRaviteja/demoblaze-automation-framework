import pytest

from pages.inventory_page import InventoryPage
from utils.db import save_result


def pytest_runtest_logreport(report):
    """Runs after every test and stores its result in MySQL (if configured)."""
    if report.when == "call":
        save_result(report.nodeid, report.outcome, report.duration)


@pytest.fixture
def inventory(page) -> InventoryPage:
    """Opens the DemoBlaze store and returns the inventory page object."""
    inventory = InventoryPage(page)
    inventory.open()
    return inventory
