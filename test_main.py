import unittest
from io import BytesIO

import pandas as pd
from openpyxl import load_workbook

from main import parse_books


class BookTests(unittest.TestCase):
    def test_unknown_price_is_not_free(self):
        rows = parse_books("""
            <article class="product_pod"><h3><a title="A"></a></h3>
              <p class="price_color">£12.30</p></article>
            <article class="product_pod"><p class="price_color">£0.00</p></article>
            <article class="product_pod"><p class="price_color">Unavailable</p></article>
            <article class="product_pod"></article>
        """)
        self.assertEqual(rows[0]["Title"], "A")
        self.assertEqual([row["Price"] for row in rows], [12.3, 0.0, None, None])
        buffer = BytesIO()
        pd.DataFrame(rows).to_excel(buffer, index=False, engine="openpyxl")
        sheet = load_workbook(buffer).active
        self.assertEqual([sheet.cell(i, 2).value for i in range(2, 6)],
                         [12.3, 0, None, None])

    def test_empty_catalogue(self):
        self.assertEqual(parse_books("<html></html>"), [])
