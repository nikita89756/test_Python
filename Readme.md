## Установка

```bash
pip install -r requirements.txt
```

## Запуск

Пример команды для расчета:

```bash
python main.py --files ./test_files/economic2.csv ./test_files/economic1.csv --report avg-gdp
```

### Параметры

- `--files`: пути к одному или нескольким CSV-файлам.
- `--report`: название отчета (сейчас доступен `avg-gdp`).

## Как добавить новый отчет

Архитектура позволяет легко добавлять новые виды анализа. Для этого:

- Создайте класс-наследник от `BaseReport`.
- Реализуйте в нем метод `generate`.
- Добавьте новый класс в словарь `ReportFactory`.

## Тесты

Запуск тестов:

```bash
pytest -v
```