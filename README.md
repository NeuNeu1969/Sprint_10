# Автотесты сервиса «Яндекс.Маршруты»

UI-тесты на Selenium и pytest с паттерном Page Object и отчётом Allure.

## Структура

- `locators/` — локаторы
- `pages/` — объекты страниц
- `test/` — тесты по блокам проверок
- `data.py` — тестовые данные
- `allure_results/` — результаты прогона

## Запуск

    pip install -r requirements.txt
    pytest test --alluredir=allure_results
    allure serve allure_results

## Найденные баги

Описания тарифов «Сонный» и «Разговорчивый» перепутаны. Эти проверки помечены `xfail`.
