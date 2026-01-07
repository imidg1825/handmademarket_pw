import re

from playwright.sync_api import Page, expect


def test_smoke_languages_catalog(page: Page, app_base_url: str) -> None:
    # EN
    page.goto(f"{app_base_url}/en/catalog/", wait_until="domcontentloaded")
    expect(page).to_have_url(re.compile(r".*/en/catalog/?$"))
    expect(
        page.get_by_role("heading", name=re.compile("Product Catalog", re.I))
    ).to_be_visible()

    # DE
    page.goto(f"{app_base_url}/de/catalog/", wait_until="domcontentloaded")
    expect(page).to_have_url(re.compile(r".*/de/catalog/?$"))
    expect(
        page.get_by_role("heading", name=re.compile("Produktkatalog", re.I))
    ).to_be_visible()

    # FR
    page.goto(f"{app_base_url}/fr/catalog/", wait_until="domcontentloaded")
    expect(page).to_have_url(re.compile(r".*/fr/catalog/?$"))
    expect(
        page.get_by_role("heading", name=re.compile("Catalogue de produits", re.I))
    ).to_be_visible()
