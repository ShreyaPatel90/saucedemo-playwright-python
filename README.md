# SauceDemo Playwright Automation Framework

## Project Overview

This project is a UI test automation framework developed using Python, Playwright, and Pytest.

The framework automates the SauceDemo shopping website and validates the following scenario:

1. Navigate to the SauceDemo website.
2. Log in using valid credentials.
3. Identify the highest-priced product without using the website's sorting functionality.
4. Add the highest-priced product to the shopping cart.
5. Navigate to the cart and verify that the selected product is displayed correctly.

The framework follows the Page Object Model (POM) design pattern to keep test logic separate from page interactions.