import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def app_base_url() -> str:
    return "https://mart.akatosphere.com"


def goto(page: Page, app_base_url: str, path: str) -> None:
    page.goto(f"{app_base_url}{path}", wait_until="domcontentloaded")
