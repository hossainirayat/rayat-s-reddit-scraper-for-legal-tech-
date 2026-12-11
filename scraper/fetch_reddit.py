"""Fetches recent posts and top comments from Reddit public JSON feeds."""

import json
import time
import urllib.error
import urllib.request
from typing import Any

from config import MAX_AGE_SECONDS, USER_AGENT


def _get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_subreddit_posts(subreddit: str, limit: int = 25) -> list[dict[str, Any]]:
    url = f"https://www.reddit.com/r/{subreddit}/new.json?limit={limit}"
    data = _get_json(url)
    now = time.time()
    posts = []

    for child in data.get("data", {}).get("children", []):
        post = child.get("data", {})
        created_utc = post.get("created_utc", 0)
        if now - created_utc > MAX_AGE_SECONDS:
            continue
        posts.append({
            "id": post.get("id", ""),
            "subreddit": subreddit,
            "title": post.get("title", "").strip(),
            "selftext": (post.get("selftext", "") or "").strip(),
            "author": post.get("author", "[deleted]"),
            "url": f"https://www.reddit.com{post.get('permalink', '')}",
            "created_utc": created_utc,
            "num_comments": post.get("num_comments", 0),
            "score": post.get("score", 0),
        })
    return posts


def fetch_top_comments(permalink_url: str, max_comments: int = 3) -> list[str]:
    json_url = permalink_url.rstrip("/") + ".json?limit=10"
    try:
        data = _get_json(json_url)
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
        return []
    if not isinstance(data, list) or len(data) < 2:
        return []
    comments = []
    for child in data[1].get("data", {}).get("children", []):
        if child.get("kind") != "t1":
            continue
        body = (child.get("data", {}).get("body", "") or "").strip()
        if body and body != "[deleted]" and body != "[removed]":
            comments.append(body[:400])
        if len(comments) >= max_comments:
            break
    return comments
