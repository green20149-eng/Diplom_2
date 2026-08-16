# Stellar Burgers API tests
## Установка

Установка зависимостей:

python -m pip install -r requirements.txt
```
## Запуск тестов

python -m pytest tests -v
```
## Allure
Сохранить результаты:

python -m pytest tests -v --alluredir=allure_results
```
Открыть интерактивный отчёт:

allure serve allure_results
```
Сгенерировать статический HTML-отчёт:

allure generate allure_results -o allure_report --clean

