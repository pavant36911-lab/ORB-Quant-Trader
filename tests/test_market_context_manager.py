"""
Tests for MarketContextManager.

These tests verify that CollectedData is correctly transformed into
a MarketContextSnapshot.
"""

from market_context.market_context_manager import MarketContextManager

from tests.test_market_data import (
    build_neutral_market,
)


def test_build_neutral_market_context():
    """
    Smoke test to verify that MarketContextManager
    successfully builds a MarketContextSnapshot.
    """

    manager = MarketContextManager()

    collected_data = build_neutral_market()

    snapshot = manager.build(collected_data)

    assert snapshot is not None


def test_neutral_market_context_values():
    """
    Verify that values are correctly copied into the snapshot.
    """

    manager = MarketContextManager()

    collected_data = build_neutral_market()

    snapshot = manager.build(collected_data)

    # Values copied from CollectedData
    assert snapshot.pcr == collected_data.option_chain.pcr
    assert snapshot.vix == collected_data.vix.value

    # Gap calculation
    expected_gap = round(
        (
            (collected_data.price_quote.open - collected_data.price_quote.close)
            / collected_data.price_quote.close
        ) * 100,
        2,
    )

    assert snapshot.gap_percent == expected_gap