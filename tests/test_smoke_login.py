import re

from playwright.sync_api import Page, expect


def test_smoke_login_entry_point(page: Page):
    # 1. Открываем главную страницу
    page.goto("https://mart.akatosphere.com/en/catalog/", wait_until="domcontentloaded")

    # 2. Проверяем наличие кнопки Login в хедере
    login_link = page.get_by_role("link", name=re.compile("login", re.I))
    expect(login_link).to_be_visible()
    expect(login_link).to_be_enabled()

    # 3. Кликаем по Login
    login_link.click()

    # 4. Проверяем, что открылась страница логина
    expect(page).to_have_url(re.compile(r"/login/?$"))
