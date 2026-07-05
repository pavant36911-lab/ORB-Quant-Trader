from evidence.classifier import EvidenceClassifier


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_vwap(candles):
    """
    Calculate VWAP using historical candles.

    Candle Format:
    [datetime, open, high, low, close, volume]

    Returns:
        Latest VWAP value.
    """

    cumulative_pv = 0.0
    cumulative_volume = 0.0

    for candle in candles:

        high = candle[2]
        low = candle[3]
        close = candle[4]
        volume = candle[5]

        typical_price = (high + low + close) / 3

        cumulative_pv += typical_price * volume
        cumulative_volume += volume

    if cumulative_volume == 0:
        raise ValueError("Volume cannot be zero.")

    return cumulative_pv / cumulative_volume


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles):
    """
    Generate VWAP Evidence Provider signal.

    Returns:
        Standard QDE Evidence Provider output.
    """

    vwap = calculate_vwap(candles)

    current_price = candles[-1][4]

    distance = current_price - vwap
    distance_percent = (distance / vwap) * 100

    # Determine Direction
    if abs(distance_percent) < 0.05:
        direction = "Neutral"
        strength = "At VWAP"

    elif distance_percent > 0:
        direction = "Bullish"

        classifier = EvidenceClassifier()

        strength = classifier.classify_strength(
            score=distance_percent,
            weak_threshold=0.05,
            moderate_threshold=0.25
        )

    else:
        direction = "Bearish"

        classifier = EvidenceClassifier()

        strength = classifier.classify_strength(
            score=abs(distance_percent),
            weak_threshold=0.05,
            moderate_threshold=0.25
        )

    return {
        "name": "VWAP",
        "direction": direction,
        "strength": strength,
        "values": {
            "vwap": round(vwap, 2),
            "current_price": current_price,
            "distance": round(distance, 2),
            "distance_percent": round(distance_percent, 4)
        }
    }