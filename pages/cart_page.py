
from playwright.sync_api import Page, expect


class CartPage:

    # Initialise the CartPage
    def __init__(self, page: Page):
        self.page = page

    # Verify that the selected product is present in the cart
    def verify_product_in_cart(self, product_name: str):

        # Open the shopping cart
        self.page.locator(".shopping_cart_link").click()

        # Locate the product name in the cart
        cart_product = self.page.get_by_text(product_name, exact=True)

        # Verify the expected product is displayed
        expect(cart_product).to_be_visible()