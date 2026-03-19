"""
fetcher.py — News from RSS + Twitter via multiple free methods
Nitter is mostly dead. Uses Google News RSS for Twitter accounts as fallback.
"""

import re
import time
import feedparser
import requests
from config import Config

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/xml,text/xml,*/*",
}

def _clean(text):
    return re.sub(r"<[^>]+>", "", text or "").strip()

def _parse_feed(url, limit=10):
    try:
        feed = feedparser.parse(url, request_headers=HEADERS)
        out = []
        for e in feed.entries[:limit]:
            title   = _clean(e.get("title", ""))
            summary = _clean(e.get("summary", e.get("description", "")))
            if title:
                out.append({
                    "title":   title,
                    "summary": summary[:350],
                    "link":    e.get("link", ""),
                    "pub":     e.get("published", ""),
                    "source":  _clean(feed.feed.get("title", url.split("/")[2])),
                })
        return out
    except Exception:
        return []


class NewsFetcher:

    def fetch_geo(self):
        articles = []
        for url in Config.GEOPOLITICS_RSS:
            articles.extend(_parse_feed(url, limit=8))
            time.sleep(0.2)
        return self._dedup(articles)[:50]

    def fetch_breaking(self):
        articles = []
        for url in Config.BREAKING_RSS:
            articles.extend(_parse_feed(url, limit=6))
        kws  = [k.lower() for k in Config.ALERT_KEYWORDS]
        hits = [a for a in articles if any(k in (a["title"] + a["summary"]).lower() for k in kws)]
        return self._dedup(hits)[:15]

    def fetch_tweets(self):
        """
        Try multiple free methods to get Twitter content.
        Method 1: Nitter RSS (often down, try anyway)
        Method 2: Google News RSS search for the account name (always works)
        """
        all_tweets = []

        for handle in Config.TWITTER_ACCOUNTS:
            # Method 1: Try Nitter
            tweets = self._try_nitter(handle)
            if tweets:
                all_tweets.extend(tweets)
            else:
                # Method 2: Google News search for this account/person
                tweets = self._google_news_for_account(handle)
                all_tweets.extend(tweets)
            time.sleep(0.3)

        return all_tweets

    def _try_nitter(self, handle):
        """Try each Nitter instance."""
        for instance in Config.NITTER_INSTANCES:
            try:
                url  = f"{instance}/{handle}/rss"
                feed = feedparser.parse(url, request_headers=HEADERS)
                if not feed.entries:
                    continue
                out = []
                for e in feed.entries[:5]:
                    title = _clean(e.get("title", ""))
                    if title and title != "..." and len(title) > 10:
                        out.append({
                            "handle":  handle,
                            "title":   title[:280],
                            "summary": _clean(e.get("summary", ""))[:200],
                            "source":  f"@{handle}",
                        })
                if out:
                    return out
            except Exception:
                continue
        return []

    def _google_news_for_account(self, handle):
        """
        Use Google News RSS to find recent news about/from this account.
        Works for news accounts, officials, analysts.
        """
        # Map common handles to better search terms
        search_map = {
            "Reuters":         "Reuters breaking news",
            "BBCBreaking":     "BBC breaking news",
            "AJEnglish":       "Al Jazeera latest",
            "spectatorindex":  "world news breaking",
            "POTUS":           "US President statement",
            "KremlinRussia_E": "Kremlin Russia statement",
            "MFA_China":       "China foreign ministry",
            "NATO":            "NATO statement military",
            "GeoConfirmed":    "conflict geolocated OSINT",
            "IntelCrab":       "military conflict intelligence",
            "UAWeapons":       "Ukraine weapons military",
            "zerohedge":       "finance markets economy",
            "RaoulGMI":        "macro economy finance",
        }
        query = search_map.get(handle, handle.replace("_", " "))
        url   = f"https://news.google.com/rss/search?q={query}&hl=en&gl=IN&ceid=IN:en"
        articles = _parse_feed(url, limit=3)
        return [{"handle": handle, "title": a["title"],
                 "summary": a["summary"], "source": f"@{handle} via news"} for a in articles]

    def _dedup(self, articles):
        seen, out = set(), []
        for a in articles:
            k = a["title"].lower()[:55]
            if k not in seen:
                seen.add(k); out.append(a)
        return out

    def articles_to_text(self, articles, max_chars=7000):
        lines = []
        for i, a in enumerate(articles, 1):
            src = a.get("source", a.get("handle", "?"))
            lines.append(f"{i}. [{src}] {a['title']}")
            if a.get("summary"):
                lines.append(f"   {a['summary'][:200]}")
        return "\n".join(lines)[:max_chars]

    def tweets_to_text(self, tweets, max_chars=3000):
        lines = []
        for t in tweets[:25]:
            lines.append(f"@{t['handle']}: {t['title']}")
        return "\n".join(lines)[:max_chars]
