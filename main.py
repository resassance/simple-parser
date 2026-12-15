import logging
import requests
from bs4 import BeautifulSoup
import pandas as pd
from typing import Optional, List, Dict, Union

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
URL = "http://books.toscrape.com/"
TIMEOUT = 10

def fetch_html(url: str) -> Optional[str]:
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        
        return response.text
    
    except requests.exceptions.RequestException as e:
        logging.error(f"Сетевая ошибка при запросе к {url}: {e}")
        return None

def parse_books(html: str) -> List[Dict[str, Union[str, float, None]]]:
    soup = BeautifulSoup(html, "html.parser")
    items = soup.find_all("article", class_="product_pod")
    
    data = []
    
    for item in items:
        h3_tag = item.find("h3")
        a_tag = h3_tag.find("a") if h3_tag else None
        
        if a_tag and "title" in a_tag.attrs:
            title = a_tag["title"]
        else:
            title = "Без названия"
            
        price_tag = item.find("p", class_="price_color")
        raw_price = price_tag.text.strip() if price_tag else ""
        cleaned_price = raw_price.replace("£", "").replace("Â", "").strip()

        try:
            price_float = float(cleaned_price)
        except ValueError:
            price_float = None

        data.append({
            "Title": title,
            "Price": price_float
        })
        
    return data

def main():
    logging.info("Начат сбор данных...")
    html = fetch_html(URL)
    if not html:
        logging.error("Не удалось получить HTML. Скрипт остановлен.")
        return

    books_data = parse_books(html)
    if not books_data:
        logging.warning("Данные не найдены.")
        return

    try:
        df = pd.DataFrame(books_data)
        df.to_excel("books.xlsx", index=False)
        logging.info(f"Успешно сохранено {len(books_data)} записей в books.xlsx")
    except Exception as e:
        logging.error(f"Ошибка при сохранении файла: {e}")

if __name__ == "__main__":
    main()