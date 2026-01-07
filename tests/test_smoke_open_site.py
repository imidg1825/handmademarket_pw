import re

from playwright.sync_api import Page, expect


def test_smoke_open_catalog(page: Page):
    page.goto("https://mart.akatosphere.com/en/catalog/", wait_until="domcontentloaded")

    # Проверяем, что страница реально открылась (не 4xx/5xx)
    expect(page).to_have_url(re.compile(r".*/en/catalog/?$"))

    # Проверяем видимый заголовок страницы
    expect(
        page.get_by_role("heading", name=re.compile("Product Catalog", re.I))
    ).to_be_visible()
