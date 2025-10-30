import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

# Folder for output
os.makedirs("output", exist_ok=True)

# Target URL (you can change category)
URL = "https://jiji.co.ke/cars"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 Safari/537.36 "
                  "(+https://github.com/YOUR_GITHUB_USERNAME/jiji-scraper)"
}

def scrape_page(url):
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to fetch page: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.select("div.b-list-ad-items div.b-list-ad-item")
    results = []

    for item in items:
        title = item.select_one("div.b-list-ad-item__title-text")
        price = item.select_one("div.b-list-ad-item__price")
        link = item.select_one("a")
        results.append({
            "title": title.get_text(strip=True) if title else None,
            "price": price.get_text(strip=True) if price else None,
            "url": link["href"] if link else None
        })
    return results

if __name__ == "__main__":
    print("Scraping first page of Jiji listings...")
    data = scrape_page(URL)

    if not data:
        print("No data found. You may need to update the selectors.")
    else:
        df = pd.DataFrame(data)
        filename = f"output/jiji_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df.to_csv(filename, index=False)
        print(f"Saved {len(df)} items to {filename}")
