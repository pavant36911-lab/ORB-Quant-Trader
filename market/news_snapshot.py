from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class NewsArticle:
    """
    Represents one raw news article.

    Responsibility:
        Store immutable raw news data exactly as received
        from the provider.

    Not Responsible:
        - Sentiment Analysis
        - Evidence Classification
        - Decision Making
        - Symbol Resolution
    """

    # Unique article identifier
    article_id: str

    # Article URL
    url: str

    # Raw content
    title: str
    summary: str | None

    # Source metadata
    source: str
    publisher: str | None
    language: str

    # Raw provider classification
    category: str | None
    tags: tuple[str, ...]

    # Raw symbols supplied by provider
    mentioned_symbols: tuple[str, ...]

    # Timing
    published_at: datetime
    fetched_at: datetime


@dataclass(frozen=True)
class NewsSnapshot:
    """
    Immutable snapshot of all news available
    during one collection cycle.

    Responsibility:
        Represent the complete set of raw news articles.

    Not Responsible:
        - News Analysis
        - Sentiment Analysis
        - Filtering
        - Evidence Generation
    """

    timestamp: datetime

    source: str

    articles: tuple[NewsArticle, ...]