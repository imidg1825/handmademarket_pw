import re

from playwright.sync_api import Page, expect


def test_smoke_header_elements_visible(page: Page):
    # 1) Открываем каталог (EN)
    page.goto("https://mart.akatosphere.com/en/catalog/", wait_until="domcontentloaded")

    # 2) Проверяем, что сайт действительно в каталоге
    expect(page).to_have_url(re.compile(r".*/en/catalog/?$"))

    # 3) В хедере должен быть бренд (текст HandmadeMarket)
    expect(page.get_by_text("HandmadeMarket").first).to_be_visible()

    # 4) В хедере должна быть ссылка на каталог
    # (иногда это пункт меню рядом с логотипом)
    expect(page.get_by_role("link", name=re.compile(r"Catalog", re.I))).to_be_visible()

    # 5) Переключатель языка должен содержать English
    # (обычно это кнопка/селект)
    expect(
        page.get_by_role("button", name=re.compile(r"English", re.I))
    ).to_be_visible()
