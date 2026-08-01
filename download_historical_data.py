"""
Download Historical Nifty 50 Data

Pulls 5-minute Nifty 50 candles from Upstox, month by month
(Upstox limits how much data a single request can return for
finer intervals), and saves everything into one CSV file with
the exact columns BacktestDataLoader expects:

    timestamp, open, high, low, close, volume

Run this from your project root, with your venv active:

    python scripts/download_historical_data.py
"""

import csv
import time
from datetime import date

from collectors.historical_collector import HistoricalCollector


# ----------------------------------------------------------------
# Configuration - edit these as needed
# ----------------------------------------------------------------

INSTRUMENT_KEY = "NSE_INDEX|Nifty 50"

UNIT = "minutes"

INTERVAL = "5"

# How far back to pull data. Upstox has minute-level data from
# January 2022 onward.
START_DATE = date(2023, 8, 1)

END_DATE = date(2026, 8, 1)

OUTPUT_PATH = "data/nifty50_5minute.csv"

# Pause between requests so we don't hit Upstox's rate limits.
REQUEST_DELAY_SECONDS = 0.5


def month_chunks(start: date, end: date):
    """
    Yield (chunk_start, chunk_end) date pairs, one calendar month
    at a time, covering the full start..end range.
    """

    current = start

    while current <= end:

        if current.month == 12:

            next_month = date(current.year + 1, 1, 1)

        else:

            next_month = date(current.year, current.month + 1, 1)

        chunk_end = min(next_month, end)

        yield current, chunk_end

        current = next_month


def download() -> None:
    """
    Download all candles for the configured range and write them
    to OUTPUT_PATH as a single CSV file.
    """

    collector = HistoricalCollector()

    all_candles = []

    for chunk_start, chunk_end in month_chunks(START_DATE, END_DATE):

        from_date = chunk_start.isoformat()

        to_date = chunk_end.isoformat()

        print(f"Fetching {from_date} to {to_date} ...")

        try:

            historical_candles = collector.collect(
                instrument_key=INSTRUMENT_KEY,
                from_date=from_date,
                to_date=to_date,
                unit=UNIT,
                interval=INTERVAL,
            )

        except Exception as error:

            print(f"  Failed for {from_date} to {to_date}: {error}")

            continue

        print(f"  Got {len(historical_candles.candles)} candles.")

        all_candles.extend(historical_candles.candles)

        time.sleep(REQUEST_DELAY_SECONDS)

    # De-duplicate (Upstox chunk boundaries can overlap) and sort.
    unique_candles = {
        candle.timestamp: candle
        for candle in all_candles
    }

    sorted_candles = sorted(
        unique_candles.values(),
        key=lambda candle: candle.timestamp,
    )

    print(f"Total unique candles: {len(sorted_candles)}")

    with open(OUTPUT_PATH, "w", newline="") as csv_file:

        writer = csv.writer(csv_file)

        writer.writerow(
            ["timestamp", "open", "high", "low", "close", "volume"]
        )

        for candle in sorted_candles:

            writer.writerow(
                [
                    candle.timestamp.isoformat(),
                    candle.open,
                    candle.high,
                    candle.low,
                    candle.close,
                    candle.volume,
                ]
            )

    print(f"Saved to {OUTPUT_PATH}")


if __name__ == "__main__":

    download()