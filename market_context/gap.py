# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_gap(daily_candles):
    """
    Calculate the opening gap using daily candles.

    Args:
        daily_candles : List of daily candles
                        Format:
                        [datetime, open, high, low, close, volume]

    Returns:
        previous_close,
        today_open,
        gap_points,
        gap_percent
    """

    if len(daily_candles) < 2:
        raise ValueError(
            "Gap Context requires at least two daily candles."
        )

    previous_close = daily_candles[-2][4]
    today_open = daily_candles[-1][1]

    gap_points = today_open - previous_close

    gap_percent = (
        gap_points / previous_close
    ) * 100

    return (
        round(previous_close, 2),
        round(today_open, 2),
        round(gap_points, 2),
        round(gap_percent, 2)
    )


def classify_gap(gap_percent):
    """
    Classify gap state and category.

    State:
        Gap Up
        Gap Down
        Flat

    Category:
        Small
        Medium
        Large
    """

    # ---------- State ----------

    if abs(gap_percent) < 0.10:
        state = "Flat"

    elif gap_percent > 0:
        state = "Gap Up"

    else:
        state = "Gap Down"

    # ---------- Category ----------

    absolute_gap = abs(gap_percent)

    if absolute_gap < 0.30:
        category = "Small"

    elif absolute_gap < 0.75:
        category = "Medium"

    else:
        category = "Large"

    return state, category


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_context(daily_candles):
    """
    Generate Gap Market Context.

    Returns:
        Standard Market Context object.
    """

    (
        previous_close,
        today_open,
        gap_points,
        gap_percent
    ) = calculate_gap(daily_candles)

    state, category = classify_gap(gap_percent)

    return {
        "name": "Gap",
        "state": state,
        "category": category,
        "values": {
            "previous_close": previous_close,
            "today_open": today_open,
            "gap_points": gap_points,
            "gap_percent": gap_percent
        }
    }