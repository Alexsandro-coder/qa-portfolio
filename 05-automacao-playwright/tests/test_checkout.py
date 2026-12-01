import pytest
from playwright.sync_api import Page, expect

from pages import CartPage, CheckoutPage, InventoryPage


def test_complete_checkout_success(login_page_success: Page):
    """VF-23 / VF-27 / VF-28: Fluxo E2E completo de checkout até a confirmação do pedido."""
    inventory_page = InventoryPage(login_page_success)
    cart_page = CartPage(login_page_success)
    checkout_page = CheckoutPage(login_page_success)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/cart.html")

    cart_page.proceed_to_checkout()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    expect(checkout_page.title).to_have_text("Checkout: Your Information")

    checkout_page.fill_customer_info("Alex", "Sandro", "57460000")
    expect(login_page_success).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    expect(checkout_page.title).to_have_text("Checkout: Overview")
    expect(checkout_page.summary_total).to_contain_text("Total: $32.39")

    checkout_page.finish_checkout()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Sandro", "57460000", "Error: First Name is required"),
        ("Alex", "", "57460000", "Error: Last Name is required"),
        ("Alex", "Sandro", "", "Error: Postal Code is required"),
    ],
)
def test_checkout_required_fields_validation(
    login_page_success: Page,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
):
    """VF-24 / VF-25 / VF-26: Validar mensagens de erro de campos obrigatórios no checkout."""
    inventory_page = InventoryPage(login_page_success)
    cart_page = CartPage(login_page_success)
    checkout_page = CheckoutPage(login_page_success)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/cart.html")

    cart_page.proceed_to_checkout()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

    checkout_page.fill_customer_info(first_name, last_name, postal_code)
    expect(checkout_page.error_alert).to_be_visible()
    expect(checkout_page.error_alert).to_have_text(expected_error)

def test_cancel_checkout_returns_to_cart(login_page_success: Page):
    """Cancelar preenchimento no checkout e validar retorno para o carrinho."""
    inventory_page = InventoryPage(login_page_success)
    cart_page = CartPage(login_page_success)
    checkout_page = CheckoutPage(login_page_success)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    cart_page.proceed_to_checkout()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

    checkout_page.cancel_checkout()
    expect(login_page_success).to_have_url("https://www.saucedemo.com/cart.html")
    expect(cart_page.item_name).to_have_text("Sauce Labs Backpack")