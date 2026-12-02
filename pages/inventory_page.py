
from playwright.sync_api import Page, expect


class InventoryPage:

    # Initialise the InventoryPage
    def __init__(self, page: Page):
        self.page = page

    # Verify that the inventory page is displayed
    def verify_inventory_page(self):
        expect(self.page.locator('[data-test="title"]')).to_have_text("Products")

    # Find the highest-priced product and add it to the cart
    def add_highest_price_product_to_cart(self):

        # Locate all product containers
        products = self.page.locator('[data-test="inventory-item"]')

        highest_price = -1
        highest_product = None

        # Loop through all products
        for i in range(products.count()):

            product = products.nth(i)

            # Get the product price
            price_text = product.locator('[data-test="inventory-item-price"]').inner_text()

            # Convert price from string to float
            price = float(price_text.replace("$", "").strip())

            # Compare prices
            if price > highest_price:
                highest_price = price
                highest_product = product

        # Check that a product was found
        assert highest_product is not None, "No products found"

        # Get the selected product name
        product_name = highest_product.locator('[data-test="inventory-item-name"]').inner_text()

        # Add the highest-priced product to the cart
        highest_product.get_by_role("button", name="Add to cart").click()

        return product_name
