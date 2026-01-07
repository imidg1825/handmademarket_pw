import re

from playwright.sync_api import Page, expect


def test_smoke_catalog_search_and_filters(page: Page):
    # 1) Открываем каталог
    page.goto("https://mart.akatosphere.com/en/catalog/", wait_until="domcontentloaded")
    expect(page).to_have_url(re.compile(r"/en/catalog/?$"))

    # 2) Поле поиска (самый стабильный якорь)
    search_input = page.get_by_placeholder(
        re.compile(r"start typing product name", re.I)
    )
    expect(search_input).to_be_visible()
    expect(search_input).to_be_enabled()

    # 3) Smoke: на странице должны быть элементы фильтрации (категории/города)
    # На разных версиях это может быть <select> или кастомный combobox
    category_like = page.locator("select").first.or_(
        page.locator("[role='combobox']").first
    )

    # Если ни select, ни combobox не найден — тест должен упасть (значит фильтров реально нет)
    expect(category_like).to_be_visible()
