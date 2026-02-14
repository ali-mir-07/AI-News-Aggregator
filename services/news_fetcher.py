import requests
import logging
from newsapi import NewsApiClient
from bs4 import BeautifulSoup
from datetime import datetime
from dateutil import parser
import config

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Initialize NewsAPI client
newsapi = NewsApiClient(api_key=config.NEWS_API_KEY)

def fetch_from_newsapi(query, from_date, to_date):
    """Fetches articles from NewsAPI."""
    try:
        articles = newsapi.get_everything(
            q=query,
            from_param=from_date,
            to=to_date,
            language="en",
            sort_by="relevancy",
            page_size=config.MAX_NEWS_ARTICLES
        )
        if articles.get("status") != "ok":
            logger.error(f"NewsAPI error: {articles.get('message')}")
            return []
            
        return [{
            "title": a["title"],
            "content": a["description"] or a["content"] or "",
            "source": a["source"]["name"]
        } for a in articles.get("articles", [])]
    except Exception as e:
        logger.error(f"Failed to fetch from NewsAPI: {e}")
        return []

def fetch_from_rss(url):
    """Fetches articles from an RSS feed."""
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, "xml")
        items = soup.find_all("item")

        news = []
        for item in items[:10]:
            title = item.title.text if item.title else "No Title"
            description = item.description.text if item.description else ""
            news.append({
                "title": title,
                "content": description,
                "source": url.split("//")[-1].split("/")[0]  # Simplified source name
            })
        return news
    except Exception as e:
        logger.error(f"Failed to fetch from RSS {url}: {e}")
        return []

def fetch_all_news(query, from_date, to_date):
    """Aggregates news from multiple sources."""
    data = []
    
    logger.info(f"Initiating news fetch for topic: {query}")
    
    # Source 1: NewsAPI
    data.extend(fetch_from_newsapi(query, from_date, to_date))

    # Source 2: BBC RSS
    data.extend(fetch_from_rss("https://feeds.bbci.co.uk/news/rss.xml"))

    # Source 3: Reuters RSS
    data.extend(fetch_from_rss("https://www.reutersagency.com/feed/?best-topics=business-finance"))

    logger.info(f"Fetched {len(data)} articles in total.")
    return data
