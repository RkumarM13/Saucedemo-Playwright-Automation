# Sauce Demo Automation

![Playwright CI](https://github.com)

End-to-end browser tests built using Python, Playwright, and Pytest.

## Coverage
- Login checks (valid and locked user)
- Inventory sorting and item removal
- Full checkout and missing zip code check

## How to Run Locally
```bash
pip install -r requirements.txt
playwright install
python -m pytest --headed
```
