from playwright.sync_api import Page

from pages import InventoryPage


def test_sort_products_by_price_low_to_high(login_page_success: Page):
    """Ordenar catálogo por menor preço e validar ordem crescente dos valores."""
    inventory_page = InventoryPage(login_page_success)

    inventory_page.sort_by("lohi")
    prices = inventory_page.get_all_prices()

    assert prices == sorted(prices)