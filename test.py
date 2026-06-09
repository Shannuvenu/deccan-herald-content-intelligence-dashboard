import feedparser

rss_url = "https://www.deccanherald.com/rss/business-168.rss"

feed = feedparser.parse(rss_url)

print(feed)