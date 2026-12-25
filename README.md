# Учебный калькулятор — МДК 02.02

[![Python CI](https://github.com/noowords/mdk-calculator/actions/workflows/python-ci.yml/badge.svg)](https://github.com/noowords/mdk-calculator/actions)

## Запуск

Python 3.14: `py -X utf8 calculator.py` (Windows), `python calculator.py` (Linux).
Операции: `+`, `-`, `*`, `/`, `**`, `sqrt`; команды `history`, `clear`, `exit`.
При sqrt вводится только первое число. История хранится в памяти текущего сеанса.
`clear` очищает историю; отдельного регистра результата нет.

## Проверки

```sh
python -m pip install -r requirements-dev.txt
python -m flake8 .
python -m coverage run -m unittest discover -v
python -m coverage report -m --fail-under=80
```

Контракт divide: для конечных чисел возвращает a / b; при b == 0, включая -0.0,
вызывает ZeroDivisionError. CLI перехватывает исключение и продолжает работу.
`division_case.py` — отдельный учебный пример регрессионного дефекта, не подмена
рабочей функции калькулятора.

## Ограничения

Формат чисел — Python float (десятичная точка). Это учебная программа, не
финансовый калькулятор. Отдельная проверка NaN/бесконечности не реализована.
Переполнение степени и комплексные результаты не входят в приёмочные требования.
Нет сохранения истории между запусками. Независимая рецензия не подменяется
авторской самопроверкой. Наличие workflow не означает фактический запуск Actions.
