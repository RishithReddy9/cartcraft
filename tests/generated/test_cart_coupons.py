import pytest
from playwright.sync_api import expect
from tests.pages.cart_page import CartPage

@pytest.mark.case("TC-CC-1-08")
def test_apply_coupon_code_with_mixed_case_and_whitespace_trims_successfully(page, base_url):
    cart = CartPage(page, base_url)
    cart.open()

    # Preconditions: Cart has subtotal Rs 1000
    expect(cart.subtotal).to_have_text("Rs 1000")

    # Step 1: Enter coupon code '  save10  ' with leading and trailing spaces and mixed case
    # Step 2: Apply the coupon
    cart.click_apply_coupon("  save10  ")

    # Expected: Coupon SAVE10 applied message is shown
    expect(cart.message).to_have_text("Coupon SAVE10 applied")

    # discount line shows Rs 100.00
    expect(cart.discount).to_have_text("Rs 100.00")

    # total is Rs 1062.00 (subtotal 1000 - discount 100 + tax 18% on 900)
    expect(cart.total).to_have_text("Rs 1062.00")

@pytest.mark.case("TC-CC-1-12")
def test_apply_unknown_coupon_with_leading_trailing_spaces_shows_invalid_coupon_and_total_unchanged(page, base_url):
    cart = CartPage(page, base_url)
    cart.open()

    # Preconditions: Cart has subtotal Rs 1000
    expect(cart.subtotal).to_have_text("Rs 1000")

    # Step 1: Enter coupon code '  unknown  ' with spaces
    # Step 2: Apply the coupon
    cart.click_apply_coupon("  unknown  ")

    # Expected: Message 'Invalid coupon' is shown
    expect(cart.message).to_have_text("Invalid coupon")

    # discount line is empty
    expect(cart.discount).to_have_text("")

    # total remains Rs 1180.00 (subtotal 1000 + tax 18%)
    expect(cart.total).to_have_text("Rs 1180.00")
