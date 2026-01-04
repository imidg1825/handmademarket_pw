import re

import pytest
from playwright.sync_api import Page, expect


CATALOG_URL = "https://mart.akatosphere.com/en/catalog/"
MIN_CARDS = 6


@pytest.mark.smoke
def test_smoke_catalog_cards(page: Page):
    page.goto(CATALOG_URL, wait_until="domcontentloaded")
    expect(page).to_have_url(re.compile(r".*/en/catalog/?"))

    img = page.locator("img")
    add_to_cart = page.locator("text=/add to cart/i")

    # Карточки товаров: картинка + кнопка Add to Cart
    cards = page.locator("div").filter(has=img).filter(has=add_to_cart)
    count = cards.count()

    # Smoke: каталог жив и не пуст
    assert count >= MIN_CARDS, f"Слишком мало карточек товаров: {count}"
