import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.fixture
def login_page_success(page: Page) -> Page:
    login_page = LoginPage(page)
    login_page.base_url()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    return page

@pytest.fixture
def page_with_item(login_page_success: Page) -> Page:
    inventory_page = InventoryPage(login_page_success)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    return login_page_success