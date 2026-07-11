from datetime import datetime

from market.news_provider import NewsProvider
from market.news_snapshot import NewsSnapshot


class NewsCollector:
    """
    Collects news articles from any NewsProvider and
    converts them into an immutable NewsSnapshot.
    """

    def __init__(self, provider: NewsProvider):
        self._provider = provider

    def collect(
        self,
        instrument_key: str,
    ) -> NewsSnapshot:
        """
        Collect news articles for an instrument.
        """

        articles = self._provider.collect(
            instrument_key=instrument_key,
        )

        return NewsSnapshot(
            timestamp=datetime.now(),
            source=self._provider.source_name,
            articles=tuple(articles),
        )