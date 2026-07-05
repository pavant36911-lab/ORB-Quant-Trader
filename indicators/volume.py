from evidence.classifier import EvidenceClassifier

import pandas as pd


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_rvol(candles, period=20):
    """
    Calculate Relative Volume (RVOL).

    Args:
        candles : Raw historical candles
        period  : Average volume period

    Returns:
        current_volume, average_volume, rvol
    """

    df = pd.DataFrame(
        candles,
        columns=[
            "datetime",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "oi"
        ]
    )

    current_volume = df["volume"].iloc[-1]

    average_volume = (
        df["volume"]
        .rolling(window=period)
        .mean()
        .iloc[-1]
    )

    # -----------------------------
    # Validation
    # -----------------------------

    if average_volume == 0 or pd.isna(average_volume):
        raise ValueError(
            "Average volume is zero. "
            "Volume Analysis requires a traded instrument "
            "(e.g. NIFTY Future), not an index."
        )

    rvol = current_volume / average_volume

    return (
        round(current_volume, 2),
        round(average_volume, 2),
        round(rvol, 2)
    )


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles, period=20):
    """
    Evidence Provider: Volume Analysis

    Purpose:
        Measures market participation using Relative Volume.

    Question Answered:
        Is the current market move supported by participation?

    Returns:
        Standard QDE Evidence Provider.
    """

    classifier = EvidenceClassifier()

    current_volume, average_volume, rvol = calculate_rvol(
        candles,
        period
    )

    strength = classifier.classify_strength(
        score=rvol,
        weak_threshold=0.8,
        moderate_threshold=1.2
    )

    return {
        "name": "Volume",
        "direction": "Neutral",
        "strength": strength,
        "values": {
            "current_volume": current_volume,
            "average_volume": average_volume,
            "rvol": rvol,
            "period": period
        }
    }