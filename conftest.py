
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():

    # Start Playwright
    with sync_playwright() as playwright:

        # Launch the browser
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        # Create a new browser context
        context = browser.new_context()

        # Create a new page
        page = context.new_page()

        try:
            # Navigate to the SauceDemo website
            page.goto("https://www.saucedemo.com/")

            # Provide the page to the test
            yield page

        finally:
            # Close the context and browser after the test
            context.close()
            browser.close()