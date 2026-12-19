import re
from playwright.sync_api import Page, expect

def test_add_items_to_cart(logged_in_page: Page):
    logged_in_page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(logged_in_page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")

    logged_in_page.locator('[data-test="shopping-cart-link"]').click()
    expect(logged_in_page).to_have_url(re.compile(".*cart.html"))
    expect(logged_in_page.locator('.cart_list [data-test="inventory-item-name"]')).to_have_text("Sauce Labs Backpack")

def test_end_to_end_checkout(logged_in_page: Page):
    logged_in_page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(logged_in_page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")

    logged_in_page.locator('[data-test="shopping-cart-link"]').click()
    logged_in_page.locator('[data-test="checkout"]').click()

    logged_in_page.locator('[data-test="firstName"]').fill("Razor")
    logged_in_page.locator('[data-test="lastName"]').fill("Hunt")
    logged_in_page.locator('[data-test="postalCode"]').fill("131313")
    logged_in_page.locator('[data-test="continue"]').click()

    logged_in_page.locator('[data-test="finish"]').click()
    expect(logged_in_page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")

def test_checkout_missing_postal_code(logged_in_page: Page):
    logged_in_page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(logged_in_page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")

    logged_in_page.locator('[data-test="shopping-cart-link"]').click()
    logged_in_page.locator('[data-test="checkout"]').click()

    logged_in_page.locator('[data-test="firstName"]').fill("Razor")
    logged_in_page.locator('[data-test="lastName"]').fill("Hunt")
    logged_in_page.locator('[data-test="postalCode"]').fill("")
    logged_in_page.locator('[data-test="continue"]').click()

    expect(logged_in_page.locator('[data-test="error"]')).to_have_text("Error: Postal Code is required")
