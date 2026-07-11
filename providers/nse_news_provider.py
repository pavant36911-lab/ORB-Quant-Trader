from market.news_provider import NewsProvider
from market.news_snapshot import NewsArticle


class NSENewsProvider(NewsProvider):
    """
    News provider for NSE corporate announcements.

    Status:
        Not implemented yet.

    Future:
        Fetch announcements from NSE and map them
        to NewsArticle domain objects.
    """

    @property
    def source_name(self) -> str:
        return "nse"

    def collect(
        self,
        instrument_key: str,
    ) -> list[NewsArticle]:

        raise NotImplementedError(
            "NSENewsProvider is not implemented yet."
        )