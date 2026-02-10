# Macroeconomics Report

Небольшой CLI-скрипт для формирования отчётов по макроэкономическим данным из CSV-файлов.
Сейчас реализован отчёт `average-gdp`, который считает среднее значение ВВП по странам
на основе всех переданных файлов и выводит результат в консоль в виде таблицы.

## Запуск

```bash
python main.py --files data/economic1.csv data/economic2.csv --report average-gdp
```

![Пример запуска](docs/screenshots/run.png)

## Как добавить новый отчёт

Добавьте функцию в `src/reports.py` и зарегистрируйте её в словаре `REPORTS`.
