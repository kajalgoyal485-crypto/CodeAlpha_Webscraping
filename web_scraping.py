import requests
from bs4 import BeautifulSoup
import pandas as pd

ratings = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
books = []

for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    for b in soup.find_all("article", class_="product_pod"):
        books.append({
            "title": b.h3.a["title"],
            "price": float(b.find("p", class_="price_color").text.replace("£", "")),
            "rating": ratings[b.find("p", class_="star-rating")["class"][1]],
            "availability": b.find("p", class_="availability").text.strip()
        })
    print("Page", page, "ho gaya")

df = pd.DataFrame(books)
df.to_csv("books.csv", index=False)
print(len(df), "books mil gayi")
print(df.head())