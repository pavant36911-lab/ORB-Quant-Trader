from unittest.mock import Mock

from market_context.builder import MarketContextBuilder
from market_context.market_context_snapshot import MarketContextSnapshot


class TestMarketContextBuilder:

    def setup_method(self):
        self.builder = MarketContextBuilder()

    def test_should_build_market_context_snapshot(self):

        collected_data = Mock()

        result = self.builder.build(collected_data)

        assert isinstance(result, MarketContextSnapshot)