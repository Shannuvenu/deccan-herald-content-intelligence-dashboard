import feedparser
import pandas as pd

rss_url = "https://www.deccanherald.com/rss/business-168.rss"

feed = feedparser.parse(rss_url)

print("Feed Title:", feed.feed.get("title", "No Title"))
print("Total Entries:", len(feed.entries))

rows = []

for entry in feed.entries:
    rows.append({
        "title": entry.get("title", ""),
        "published": entry.get("published", ""),
        "url": entry.get("link", "")
    })

df = pd.DataFrame(rows)

print(df.head())

df.to_csv("dh_articles.csv", index=False)

print(f"\nCollected {len(df)} articles")
print("Saved as dh_articles.csv")