from datetime import datetime

from market.news_snapshot import (
    NewsArticle,
    NewsSnapshot,
)


article = NewsArticle(
    article_id="NEWS-001",

    url="https://example.com/news/001",

    title="RBI keeps repo rate unchanged",

    summary="Reserve Bank of India keeps the repo rate unchanged during the latest MPC meeting.",

    source="NewsAPI",

    publisher="Reuters",

    language="en",

    category="Economy",

    tags=(
        "RBI",
        "Interest Rate",
        "Economy",
    ),

    mentioned_symbols=(
        "NIFTY",
        "BANKNIFTY",
    ),

    published_at=datetime.now(),

    fetched_at=datetime.now(),
)


snapshot = NewsSnapshot(
    timestamp=datetime.now(),

    source="NewsAPI",

    articles=(article,),
)

print()
print(snapshot)

assert len(snapshot.articles) == 1

assert snapshot.articles[0].publisher == "Reuters"

print("\n✅ NewsSnapshot Test Passed")