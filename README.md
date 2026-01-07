# HandmadeMarket — UI Smoke Tests (Playwright + Pytest)

Проект с автоматизированными UI smoke-тестами для публичной части сайта **HandmadeMarket**.

**Сайт:** https://mart.akatosphere.com/en/catalog/  
**Тип тестирования:** UI / Smoke (без авторизации)  
**Цель:** Проверка базовой работоспособности и ключевых пользовательских сценариев  

---

## Технологии и инструменты

- Python 3
- Pytest
- Playwright (sync API)
- VS Code
- Chromium (Playwright browser)

---

## Окружение

- ОС: Windows
- Браузер: Chromium
- Интерфейс сайта: EN / DE / FR
- Авторизация: ❌ (public-часть)

---

## Структура проекта

handmademarket_pw/
├── pages/ # page objects (если будут расширяться)
├── tests/ # smoke-тесты
│ ├── test_smoke_open_site.py
│ ├── test_smoke_header.py
│ ├── test_smoke_filters.py
│ ├── test_smoke_languages.py
│ ├── test_smoke_login.py
│ └── test_smoke_cards.py
├── conftest.py # pytest fixtures
├── pytest.ini # конфигурация pytest
└── README.md

---

## Какие тесты реализованы

### Smoke-набор (`tests/`)

- **Открытие сайта и каталога**
- **Проверка хедера и навигации**
- **Поиск и фильтры**
- **Переключение языков**
- **Редиректы на login для Add to Cart / Favorite**
- **Каталог товаров: наличие карточек**

### Каталог товаров проверяется по признакам:
- наличие изображения (`img`)
- наличие кнопки **Add to Cart**

> Проверка семантики и качества данных намеренно вынесена за рамки smoke-уровня.

---

## Запуск тестов

### Установка зависимостей
```bash
pip install -r requirements.txt
python -m playwright install
Запуск всех тестов
pytest -q

Запуск одного теста
pytest tests/test_smoke_cards.py -q

Запуск с логами
pytest -s

Маркеры

Используется маркер smoke:

pytest -m smoke

Известное ограничение / выявленный дефект (важно)
Доступность / семантика: переход в карточку товара

Страница: /en/catalog/

Фактическое поведение

Название товара отображается как текст (h5.card-title)

Переход в карточку товара реализован через кликабельный контейнер

Используется JS-обработчик + data-product-url

Отсутствует семантическая ссылка <a href="...">

Почему это проблема

Нарушается accessibility (скринридеры, клавиатурная навигация)

Нельзя использовать стабильные локаторы:

page.get_by_role("link", name="Product name")


Автотесты вынуждены использовать нестабильные CSS / DOM-локаторы

Ожидаемое поведение

Название товара или вся карточка должны быть оформлены как:

<a href="/en/catalog/1/">Product name</a>

Примечание

Проблема воспроизводится на всех карточках, так как используется единый компонент
product-clickable-area, различается только data-product-url.

Severity: Minor
(может быть повышен до Major при требованиях по accessibility)

Ручное тестирование

Дополнительно проводилось ручное и exploratory-тестирование.
Все найденные дефекты задокументированы отдельно в Google Docs.

Статус

✅ Все автоматизированные smoke-тесты проходят
📌 Проект готов к расширению (page objects, regression, CI)
## Code style

Проект использует Ruff для проверки стиля и импортов.

Проверка:
```bash
ruff check .
