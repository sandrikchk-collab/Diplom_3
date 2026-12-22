# Diplom_3 — UI-автотесты Stellar Burgers

UI-автотесты на Selenium + pytest с Page Object Model и отчётом Allure для учебного сервиса [Stellar Burgers](https://stellarburgers.education-services.ru/). Каждый тест запускается в Google Chrome и Mozilla Firefox.

## Что проверяется
| Файл | Проверки |
|---|---|
| `tests/test_main_functionality.py` | переходы в «Конструктор» и «Ленту заказов», открытие и закрытие окна с деталями ингредиента, счётчик ингредиента |
| `tests/test_order_feed.py` | после нового заказа растут счётчики «Выполнено за всё время» и «Выполнено за сегодня», номер заказа появляется в разделе «В работе» |

## Структура
- `pages/` — Page Object: `BasePage`, `MainPage`, `LoginPage`, `FeedPage`
- `locators/` — локаторы для шапки и каждой страницы
- `data.py` — URL, названия ингредиентов, список браузеров
- `helpers.py` — создание и удаление пользователя через API
- `tests/` — тесты и фикстуры (`conftest.py`)
- `allure_results/` — результаты прогона для отчёта Allure

## Запуск
Нужны установленные Google Chrome и Mozilla Firefox. Драйверы Selenium скачает сам.
```bash
pip install -r requirements.txt
pytest                       # результаты пишутся в allure_results
pytest --headless            # то же без открытия окон браузера
allure serve allure_results  # открыть отчёт
```
