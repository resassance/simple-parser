# Книги из каталога в Excel

Скрипт берёт **одну страницу** учебного магазина [Books to Scrape](https://books.toscrape.com/) и сохраняет названия и цены в `books.xlsx`. Перехода по следующим страницам нет.

[Скачать пример Excel](examples/books.xlsx) · [Разбор карточек](main.py) · [Тесты без сети](test_main.py)

| Title | Price (GBP) |
| --- | ---: |
| Demo book | 12.30 |
| Free sample | 0.00 |
| Price unavailable | |

В примере используются вымышленные данные. Если цена не указана или её не удалось разобрать, ячейка остаётся пустой. Нулевая цена сохраняется как число, поэтому бесплатную книгу можно отличить от карточки без цены.

## Запуск

Используйте Python 3.12 и виртуальное окружение.

```bash
git clone https://github.com/resassance/simple-parser.git
cd simple-parser
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest
python main.py
```

При успешном запуске скрипт перезапишет `books.xlsx` в текущем каталоге. Для запросов используется Requests, для разбора HTML — Beautiful Soup, для записи таблицы — pandas и openpyxl. Если сеть недоступна или на странице нет карточек, скрипт выводит сообщение и не обновляет файл.
