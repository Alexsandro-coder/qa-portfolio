from playwright.sync_api import Page

from .base_page import BasePage


class InventoryPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.add_backpack_button = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.remove_backpack_button = page.locator('[data-test="remove-sauce-labs-backpack"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_list = page.locator('[data-test="inventory-item"]')
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')

    def add_backpack_to_cart(self):
        self.add_backpack_button.click()

    def remove_backpack_to_cart(self):
        self.remove_backpack_button.click()

    def go_to_cart(self):
        self.cart_link.click()

    def sort_by(self, option_value: str):
        self.sort_dropdown.select_option(option_value)

    def get_all_prices(self) -> list[float]:
        prices_text = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "")) for price in prices_text]