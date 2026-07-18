from market_context.gap import GapContext


def test_gap_context():
    previous_close = 25000.00
    today_open = 25125.00

    gap = GapContext.calculate(
        previous_close=previous_close,
        open_price=today_open,
    )

    assert gap == 0.5