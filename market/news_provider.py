from abc import ABC, abstractmethod

from market.news_snapshot import NewsArticle


class NewsProvider(ABC):
    """
    Abstract provider for news sources.

    Responsibility:
        Fetch raw news articles from any provider
        and return domain NewsArticle objects.

    Not Responsible:
        - Trading logic
        - Sentiment analysis
        - Filtering
        - Decision making
    """

    @property
    @abstractmethod
    def source_name(self) -> str:
        """
        Provider name.
        """
        pass

    @abstractmethod
    def collect(
        self,
        instrument_key: str,
    ) -> list[NewsArticle]:
        """
        Collect news articles for an instrument.
        """
        pass