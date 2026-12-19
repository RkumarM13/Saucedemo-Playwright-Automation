import re
from playwright.sync_api import Page, expect

def test_valid_login(logged_in_page: Page):
    expect(logged_in_page).to_have_url(re.compile(".*inventory.html"))
    expect(logged_in_page.locator(".title")).to_have_text("Products")

def test_invalid_login_locked_user(page: Page):
    page.goto("https://saucedemo.com")
    page.locator('[data-test="username"]').fill("locked_out_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()

    error_message = page.locator('[data-test="error"]')
    expect(error_message).to_be_visible()
    expect(error_message).to_contain_text("Sorry, this user has been locked out")
