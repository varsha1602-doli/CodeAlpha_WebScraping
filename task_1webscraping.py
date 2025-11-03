import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://quotes.toscrape.com/page/{}/"
all_quotes = []

for page in range(1, 11):
    url = base_url.format(page)
    response = requests.get(url)
    if response.status_code != 200:
        break
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")
    for quote in quotes:
        text = quote.find("span", class_="text").get_text(strip=True)
        author = quote.find("small", class_="author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]
        all_quotes.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })
    print(f"Page {page} scraped successfully.")

df = pd.DataFrame(all_quotes)
df.to_csv("web_scraping_quotes_dataset.csv", index=False, encoding="utf-8")
print("\nWeb Scraping Completed Successfully!")
print(f"Total Quotes Collected: {len(df)}")
print(df.head())
