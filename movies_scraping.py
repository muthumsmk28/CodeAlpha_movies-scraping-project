import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.imdb.com/chart/top/"

response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

movies = []
rows = soup.select("table tbody tr")

for row in rows:
    title_column = row.select_one(".titleColumn")
    rating_column = row.select_one(".imdbRating strong")

    if title_column and rating_column:
        title = title_column.get_text(strip=True)
        rating = rating_column.get_text(strip=True)
        movies.append([title, rating])

df = pd.DataFrame(movies, columns=["Title", "Rating"])
df.to_csv("imdb_top250.csv", index=False, encoding="utf-8")

print("Scraping Completed! File saved as imdb_top250.csv")
