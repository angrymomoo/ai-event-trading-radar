"""
Reddit public-data source for AI Event Trading Radar.

This module is intended for read-only Reddit Data API access.
API access is currently pending Reddit approval.

No credentials or API secrets are stored in this repository.
"""

from dataclasses import dataclass
from typing import Optional


TARGET_SUBREDDITS = [
    "worldnews",
    "geopolitics",
    "economics",
    "investing",
    "stocks",
    "wallstreetbets",
    "CryptoCurrency",
]


@dataclass
class RedditPost:
    """Normalized public Reddit post used by the event pipeline."""

    post_id: str
    subreddit: str
    title: str
    text: str
    created_utc: float
    score: int
    comment_count: int
    permalink: str


def normalize_post(raw_post: dict) -> Optional[RedditPost]:
    """
    Convert a public Reddit post into the internal event-radar format.

    Only public post information required for event detection is retained.
    """

    if not raw_post:
        return None

    return RedditPost(
        post_id=raw_post.get("id", ""),
        subreddit=raw_post.get("subreddit", ""),
        title=raw_post.get("title", ""),
        text=raw_post.get("selftext", ""),
        created_utc=raw_post.get("created_utc", 0),
        score=raw_post.get("score", 0),
        comment_count=raw_post.get("num_comments", 0),
        permalink=raw_post.get("permalink", ""),
    )


def fetch_recent_posts():
    """
    Retrieve recent public posts from approved target subreddits.

    Reddit Data API authentication and network requests will be implemented
    after API access has been approved.

    The integration will be read-only and will not post, comment, vote,
    message users, or perform moderation actions.
    """

    raise RuntimeError(
        "Reddit Data API integration is disabled until API access is approved."
    )


if __name__ == "__main__":
    print("Reddit source module loaded.")
    print("API integration status: pending approval.")
    print("Target subreddits:")

    for subreddit in TARGET_SUBREDDITS:
        print(f"  r/{subreddit}")
