import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
from urllib.parse import urljoin

# Website URL
BASE_URL = "https://www.deccanherald.com"

# Request Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Fetch webpage
    response = requests.get(BASE_URL, headers=headers, timeout=10)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

    # Extract headlines and links
    for a in soup.find_all("a", href=True):

        headline = a.get_text(strip=True)

        # Ignore empty/small text
        if len(headline) < 20:
            continue

        article_url = urljoin(BASE_URL, a["href"])

        # Category Detection
        category = "Other"

        if "/business/" in article_url:
            category = "Business"
        elif "/sports/" in article_url:
            category = "Sports"
        elif "/entertainment/" in article_url:
            category = "Entertainment"
        elif "/india/" in article_url:
            category = "India"
        elif "/karnataka/" in article_url:
            category = "Karnataka"
        elif "/world/" in article_url:
            category = "World"
        elif "/opinion/" in article_url:
            category = "Opinion"
        elif "/education/" in article_url:
            category = "Education"

        articles.append({
            "headline": headline,
            "category": category,
            "url": article_url,
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    # Create DataFrame
    df = pd.DataFrame(articles)

    # Remove duplicate headlines
    df.drop_duplicates(subset=["headline"], inplace=True)

    # Save CSV
    df.to_csv("dh_articles.csv", index=False)

    print("\n===== SCRAPING SUCCESSFUL =====")
    print(f"Total Articles Collected: {len(df)}\n")

    print(df.head())

    print("\nCSV File Saved: dh_articles.csv")

except Exception as e:
    print("Error:", e)