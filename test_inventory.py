from playwright.sync_api import Page,expect
def test_sort_products_low_to_high(logged_in_page:Page):
    logged_in_page.locator('[data-test="product-sort-container"]').select_option("lohi")
    first_item_name = logged_in_page.locator(".inventory_item_name").first
    first_item_price = logged_in_page.locator(".inventory_item_price").first
    expect(first_item_name).to_have_text("Sauce Labs Onesie")
    expect(first_item_price).to_have_text("$7.99")

    #now test for removal of the object from the cart test
def test_remove_item_from_cart(logged_in_page:Page):
    logged_in_page.locator('[data-test= "add-to-cart-sauce-labs-backpack"]').click()
    cart_badge=logged_in_page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("1")

    logged_in_page.locator('[data-test= "remove-sauce-labs-backpack"]').click()
    expect(cart_badge).not_to_be_visible()
    