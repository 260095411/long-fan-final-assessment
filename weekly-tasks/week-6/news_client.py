"""NewsAPI access, scoring and filtering for the Week 6 news desk.

Only the deployed free tier is used: /v2/everything, English, one page at a time.
"""

from __future__ import annotations

import os
import re
from datetime import datetime, timezone

import requests

ENDPOINT = "https://newsapi.org/v2/everything"

# Title hits are treated as stronger evidence of relevance than body hits.
WEIGHTS = {"title": 5, "description": 3, "content": 1}


class NewsError(RuntimeError):
    pass


def api_key() -> str:
    key = os.environ.get("NEWS_API_KEY", "").strip()
    if not key:
        raise NewsError("Set NEWS_API_KEY before starting the app.")
    return key


def fetch(query: str, page_size: int = 20) -> list[dict]:
    response = requests.get(
        ENDPOINT,
        params={
            "q": query,
            "pageSize": max(1, min(page_size, 100)),
            "language": "en",
            "sortBy": "publishedAt",
        },
        headers={"X-Api-Key": api_key()},
        timeout=30,
    )
    if response.status_code != 200:
        detail = response.json().get("message", response.text[:120])
        raise NewsError(f"NewsAPI returned {response.status_code}: {detail}")

    articles = response.json().get("articles", [])
    return [clean(article) for article in articles]


def clean(article: dict) -> dict:
    title = (article.get("title") or "").strip()
    return {
        "title": title,
        "description": (article.get("description") or "").strip(),
        "content": (article.get("content") or "").strip(),
        "source": (article.get("source") or {}).get("name", "unknown"),
        "url": article.get("url") or "",
        "published": article.get("publishedAt") or "",
        "image": article.get("urlToImage") or "",
    }


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", (text or "").lower())


def score(article: dict, query: str) -> int:
    """Count query terms per field, weighted. Whole phrases are not special-cased."""
    terms = set(words(query))
    if not terms:
        return 0
    total = 0
    for field, weight in WEIGHTS.items():
        hits = sum(1 for term in terms if term in set(words(article.get(field, ""))))
        total += hits * weight
    return total


def with_scores(articles: list[dict], query: str) -> list[dict]:
    for article in articles:
        article["score"] = score(article, query)
    return articles


def sort_articles(articles: list[dict], how: str) -> list[dict]:
    if how == "title":
        return sorted(articles, key=lambda article: article["title"].lower())
    if how == "relevance":
        # Newest first, then a stable sort by score keeps that order inside equal scores.
        newest = sorted(articles, key=lambda article: article["published"], reverse=True)
        return sorted(newest, key=lambda article: -article.get("score", 0))
    if how == "date":
        return sorted(articles, key=lambda article: article["published"], reverse=True)
    return articles


def parse_day(value: str):
    """Accepts 2026-11-20 or 20/11/2026; returns a UTC date or None."""
    if not value:
        return None
    for pattern in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, pattern).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def split_terms(value: str) -> list[str]:
    return [part.strip().lower() for part in re.split(r"[,;]", value or "") if part.strip()]


def keep(article: dict, filters: dict) -> bool:
    published = article["published"]
    if not published:
        return False

    stamp = datetime.fromisoformat(published.replace("Z", "+00:00"))

    start = parse_day(filters.get("from", ""))
    end = parse_day(filters.get("to", ""))
    if start and stamp < start:
        return False
    if end and stamp >= end.replace(hour=23, minute=59, second=59):
        return False

    haystack = " ".join([article["title"], article["description"], article["content"]]).lower()
    source = article["source"].lower()

    for key, field in (("topic_include", "text"), ("place_include", "text"), ("source_include", "source")):
        terms = split_terms(filters.get(key, ""))
        if terms:
            target = source if field == "source" else haystack
            if not any(term in target for term in terms):
                return False

    for key, field in (("topic_exclude", "text"), ("place_exclude", "text"), ("source_exclude", "source")):
        terms = split_terms(filters.get(key, ""))
        if terms:
            target = source if field == "source" else haystack
            if any(term in target for term in terms):
                return False

    return True
