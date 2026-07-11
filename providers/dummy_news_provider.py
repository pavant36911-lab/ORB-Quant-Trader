from datetime import datetime

from market.news_provider import NewsProvider
from market.news_snapshot import NewsArticle


class DummyNewsProvider(NewsProvider):
    """
    Dummy provider for testing and development.

    Always returns deterministic news articles.
    """

    @property
    def source_name(self) -> str:
        return "dummy"

    def collect(
        self,
        instrument_key: str,
    ) -> list[NewsArticle]:

        now = datetime.now()

        return [
            NewsArticle(
                article_id="DUMMY-001",
                url="https://dummy.news/001",
                title="Dummy News Article",
                summary="This article is generated for testing.",
                source=self.source_name,
                publisher="QDE",
                language="en",
                category="Testing",
                tags=("dummy",),
                mentioned_symbols=(instrument_key,),
                published_at=now,
                fetched_at=now,
            )
        ]