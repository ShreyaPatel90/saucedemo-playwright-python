
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from test_data.users import USERNAME, PASSWORD
from playwright.sync_api import expect


def test_add_highest_price_product_to_cart(page):

    # Create LoginPage instance and perform login
    login_page = LoginPage(page)
    login_page.login(USERNAME, PASSWORD)

    # Verify successful login
    expect(page.locator(".app_logo")).to_have_text("Swag Labs")

    # Create InventoryPage instance and verify inventory page
    inventory_page = InventoryPage(page)
    inventory_page.verify_inventory_page()

    # Find and add the highest-priced product to cart
    highest_product_name = inventory_page.add_highest_price_product_to_cart()

    # Create CartPage instance and verify product in cart
    cart_page = CartPage(page)
    cart_page.verify_product_in_cart(highest_product_name)
