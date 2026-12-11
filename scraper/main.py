"""Zero-credit Reddit ICP & Pain-Research scraper entrypoint."""

import json
import time
from datetime import datetime, timezone
from pathlib import Path

from config import HIGH_SIGNAL_KEYWORDS, MEDIUM_SIGNAL_KEYWORDS, SUBREDDITS
from fetch_reddit import fetch_subreddit_posts, fetch_top_comments


def score_post(title: str, selftext: str) -> tuple[int, list[str]]:
    text = f"{title} {selftext}".lower()
    matched = []
    score = 0
    for kw in HIGH_SIGNAL_KEYWORDS:
        if kw in text:
            matched.append(kw)
            score += 3
    for kw in MEDIUM_SIGNAL_KEYWORDS:
        if kw in text:
            matched.append(kw)
            score += 1
    return min(score, 10), matched


def run() -> None:
    results = []
    errors = []
    for sub in SUBREDDITS:
        name = sub["name"]
        try:
            posts = fetch_subreddit_posts(name, limit=sub["limit"])
        except Exception as exc:
            errors.append(f"r/{name}: {exc}")
            continue
        for post in posts:
            fit_score, matched_keywords = score_post(post["title"], post["selftext"])
            if name != "legaltech" and fit_score == 0:
                continue
            top_comments = fetch_top_comments(post["url"], max_comments=3)
            time.sleep(1.0)
            results.append({
                "id": post["id"],
                "subreddit": name,
                "category": sub["category"],
                "mode": sub["mode"],
                "title": post["title"],
                "selftext": post["selftext"][:800],
                "url": post["url"],
                "author": post["author"],
                "created_utc": post["created_utc"],
                "num_comments": post["num_comments"],
                "score": post["score"],
                "fit_score": fit_score,
                "matched_keywords": matched_keywords,
                "top_comments": top_comments,
            })
    results.sort(key=lambda x: (x["fit_score"], x["created_utc"]), reverse=True)
    out_dir = Path(__file__).resolve().parent.parent / "docs"
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_matches": len(results),
        "errors": errors,
        "posts": results,
    }
    (out_dir / "data.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Wrote {len(results)} posts to {out_dir / 'data.json'}")


if __name__ == "__main__":
    run()
