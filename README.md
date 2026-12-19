# Sauce Demo E2E Automation (Playwright + Pytest)

End-to-end UI test automation framework built with **Python**, **Playwright**, and **Pytest** targeting [Sauce Demo](https://saucedemo.com).

## Test Coverage
- **Authentication:** Valid login and locked-out user error validation
- **Shopping Cart:** Adding products and verifying cart badge and item details
- **Checkout Flow:** Complete end-to-end order placement and missing postal code validation

## How to Run Locally
```bash
pip install -r requirements.txt
playwright install
python -m pytest --headed
```
