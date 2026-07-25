"""
Unit tests for BacktestDataLoader.

These tests verify that the loader correctly:

- Reads historical CSV files.
- Validates dataset integrity.
- Filters historical data.
- Builds immutable HistoricalCandles.
- Raises the expected domain exceptions.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest

from backtesting.backtest_data_loader import BacktestDataLoader
from backtesting.exceptions import (
    DataSourceNotFoundError,
    EmptyDataSourceError,
    InvalidHistoricalDataError,
)
from market.historical_candles import (
    Candle,
    HistoricalCandles,
)


# ---------------------------------------------------------------------
# Shared Fixtures
# ---------------------------------------------------------------------


@pytest.fixture
def loader() -> BacktestDataLoader:
    """Return a fresh loader instance."""
    return BacktestDataLoader()


@pytest.fixture
def valid_dataframe() -> pd.DataFrame:
    """Return a valid historical market dataset."""

    return pd.DataFrame(
        {
            "timestamp": [
                "2026-01-01 09:15:00",
                "2026-01-01 09:16:00",
                "2026-01-01 09:17:00",
            ],
            "open": [100.0, 101.0, 102.0],
            "high": [101.0, 102.0, 103.0],
            "low": [99.5, 100.5, 101.5],
            "close": [100.5, 101.5, 102.5],
            "volume": [1000, 1200, 900],
        }
    )


@pytest.fixture
def valid_csv(
    tmp_path: Path,
    valid_dataframe: pd.DataFrame,
) -> Path:
    """Write a valid CSV file and return its path."""

    csv_file = tmp_path / "historical_data.csv"

    valid_dataframe.to_csv(
        csv_file,
        index=False,
    )

    return csv_file


@pytest.fixture
def expected_historical_candles() -> HistoricalCandles:
    """Expected HistoricalCandles object for valid test data."""

    return HistoricalCandles(
        instrument_key="NSE_INDEX|Nifty 50",
        interval="1minute",
        candles=(
            Candle(
                timestamp=datetime(2026, 1, 1, 9, 15),
                open=100.0,
                high=101.0,
                low=99.5,
                close=100.5,
                volume=1000,
            ),
            Candle(
                timestamp=datetime(2026, 1, 1, 9, 16),
                open=101.0,
                high=102.0,
                low=100.5,
                close=101.5,
                volume=1200,
            ),
            Candle(
                timestamp=datetime(2026, 1, 1, 9, 17),
                open=102.0,
                high=103.0,
                low=101.5,
                close=102.5,
                volume=900,
            ),
        ),
    )

# ---------------------------------------------------------------------
# _read_csv()
# ---------------------------------------------------------------------

class TestReadCsv:
    """Unit tests for _read_csv()."""

    def test_missing_file_raises_data_source_not_found(
        self,
        loader: BacktestDataLoader,
        tmp_path: Path,
    ) -> None:
        """A missing CSV file should raise DataSourceNotFoundError."""

        missing_file = tmp_path / "does_not_exist.csv"

        with pytest.raises(DataSourceNotFoundError):
            loader._read_csv(missing_file)

    def test_empty_csv_raises_empty_data_source(
        self,
        loader: BacktestDataLoader,
        tmp_path: Path,
    ) -> None:
        """An empty CSV file should raise EmptyDataSourceError."""

        empty_csv = tmp_path / "empty.csv"
        empty_csv.write_text("")

        with pytest.raises(EmptyDataSourceError):
            loader._read_csv(empty_csv)

    def test_csv_with_headers_but_no_records_raises_empty_data_source(
        self,
        loader: BacktestDataLoader,
        tmp_path: Path,
    ) -> None:
        """A CSV containing only headers should raise EmptyDataSourceError."""

        csv_file = tmp_path / "headers_only.csv"

        pd.DataFrame(
            columns=[
                "timestamp",
                "open",
                "high",
                "low",
                "close",
                "volume",
            ]
        ).to_csv(csv_file, index=False)

        with pytest.raises(EmptyDataSourceError):
            loader._read_csv(csv_file)

    def test_valid_csv_returns_dataframe(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A valid CSV should be read successfully."""

        dataframe = loader._read_csv(valid_csv)

        pd.testing.assert_frame_equal(
            dataframe,
            valid_dataframe,
        )

# =============================================================================
# TestValidateColumns
# =============================================================================


class TestValidateColumns:
    """Unit tests for _validate_columns()."""

    def test_all_required_columns_are_present(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Validation should succeed when all required columns exist."""

        # Should not raise.
        loader._validate_columns(valid_dataframe)

    def test_missing_single_required_column_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A missing required column should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.drop(columns=["volume"])

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Missing required columns",
        ):
            loader._validate_columns(dataframe)

    def test_missing_multiple_required_columns_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Multiple missing columns should be reported."""

        dataframe = valid_dataframe.drop(
            columns=[
                "open",
                "close",
            ]
        )

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Missing required columns",
        ):
            loader._validate_columns(dataframe)

# =============================================================================
# TestValidateRows
# =============================================================================

class TestValidateRows:
    """Unit tests for _validate_rows()."""

    def test_missing_timestamp_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing timestamp should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "timestamp"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_missing_open_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing open price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "open"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_missing_high_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing high price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "high"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_missing_low_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing low price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "low"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_missing_close_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing close price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "close"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_missing_volume_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Missing volume should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "volume"] = None

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Historical data contains missing values.",
        ):
            loader._validate_rows(dataframe)

    def test_invalid_timestamp_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Invalid timestamp should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "timestamp"] = "Not a timestamp"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid timestamp values found.",
        ):
            loader._validate_rows(dataframe)

    def test_valid_timestamp_is_accepted(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Valid timestamps should be converted to datetime."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        assert pd.api.types.is_datetime64_any_dtype(
            dataframe["timestamp"]
        )

    def test_invalid_open_value_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A non-numeric open price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe["open"] = dataframe["open"].astype(object)
        dataframe.loc[0, "open"] = "ABC"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid numeric values in 'open'.",
        ):
            loader._validate_rows(dataframe)

    def test_invalid_high_value_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A non-numeric high price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe["high"] = dataframe["high"].astype(object)
        dataframe.loc[0, "high"] = "ABC"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid numeric values in 'high'.",
        ):
            loader._validate_rows(dataframe)

    def test_invalid_low_value_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A non-numeric low price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe["low"] = dataframe["low"].astype(object)
        dataframe.loc[0, "low"] = "ABC"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid numeric values in 'low'.",
        ):
            loader._validate_rows(dataframe)

    def test_invalid_close_value_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A non-numeric close price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe["close"] = dataframe["close"].astype(object)
        dataframe.loc[0, "close"] = "ABC"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid numeric values in 'close'.",
        ):
            loader._validate_rows(dataframe)

    def test_invalid_volume_value_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A non-numeric volume should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe["volume"] = dataframe["volume"].astype(object)
        dataframe.loc[0, "volume"] = "ABC"

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Invalid volume values.",
        ):
            loader._validate_rows(dataframe)

    def test_infinite_open_price_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """An infinite open price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "open"] = float("inf")

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Price columns contain non-finite values.",
        ):
            loader._validate_rows(dataframe)

    def test_infinite_volume_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """An infinite volume should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe["volume"] = dataframe["volume"].astype(float)
        dataframe.loc[0, "volume"] = float("inf")

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Volume column contains non-finite values.",
        ):
            loader._validate_rows(dataframe)

    def test_zero_open_price_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A zero open price should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "open"] = 0.0

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Price values must be greater than zero.",
        ):
            loader._validate_rows(dataframe)

    def test_negative_volume_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A negative volume should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()
        dataframe.loc[0, "volume"] = -1

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Volume cannot be negative.",
        ):
            loader._validate_rows(dataframe)
    def test_high_lower_than_open_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """High price lower than open should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe.loc[0, "open"] = 100.0
        dataframe.loc[0, "high"] = 99.0

        with pytest.raises(
            InvalidHistoricalDataError,
            match="High price cannot be lower than open price.",
        ):
            loader._validate_rows(dataframe)
    def test_high_lower_than_close_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """High price lower than close should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe.loc[0, "high"] = 100.0
        dataframe.loc[0, "close"] = 101.0

        with pytest.raises(
            InvalidHistoricalDataError,
            match="High price cannot be lower than close price.",
        ):
            loader._validate_rows(dataframe)

    def test_low_greater_than_open_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Low price greater than open should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe.loc[0, "open"] = 100.0
        dataframe.loc[0, "low"] = 101.0

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Low price cannot be greater than open price.",
        ):
            loader._validate_rows(dataframe)
    def test_low_greater_than_close_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Low price greater than close should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe.loc[0, "open"] = 102.0
        dataframe.loc[0, "high"] = 103.0
        dataframe.loc[0, "low"] = 101.0
        dataframe.loc[0, "close"] = 100.0

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Low price cannot be greater than close price.",
        ):
            loader._validate_rows(dataframe)

    def test_valid_dataframe_passes_validation(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """A completely valid dataframe should pass validation."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        assert pd.api.types.is_datetime64_any_dtype(
            dataframe["timestamp"]
        )

    def test_no_duplicate_timestamps_passes(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Validation should succeed when timestamps are unique."""

        dataframe = valid_dataframe.copy()

        loader._validate_duplicates(dataframe)

    def test_duplicate_timestamps_raise_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Duplicate timestamps should raise InvalidHistoricalDataError."""

        dataframe = valid_dataframe.copy()

        dataframe.loc[1, "timestamp"] = dataframe.loc[0, "timestamp"]

        with pytest.raises(
            InvalidHistoricalDataError,
            match="Duplicate timestamps found",
        ):
            loader._validate_duplicates(dataframe)


class TestFilterDates:
    """Unit tests for _filter_dates()."""

    def test_no_date_filters_returns_original_dataframe(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """No start/end date should return the original dataframe."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        filtered = loader._filter_dates(
            dataframe=dataframe,
            start_date=None,
            end_date=None,
        )

        pd.testing.assert_frame_equal(filtered, dataframe)

    def test_start_date_filters_older_rows(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Rows before the start date should be filtered out."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        filtered = loader._filter_dates(
            dataframe=dataframe,
            start_date=datetime(2026, 1, 1, 9, 16),
            end_date=None,
        )

        assert len(filtered) == 2
        assert filtered.iloc[0]["timestamp"] == datetime(2026, 1, 1, 9, 16)
        assert filtered.iloc[1]["timestamp"] == datetime(2026, 1, 1, 9, 17)

    def test_end_date_filters_newer_rows(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Rows after the end date should be filtered out."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        filtered = loader._filter_dates(
            dataframe=dataframe,
            start_date=None,
            end_date=datetime(2026, 1, 1, 9, 16),
        )

        assert len(filtered) == 2
        assert filtered.iloc[0]["timestamp"] == datetime(2026, 1, 1, 9, 15)
        assert filtered.iloc[1]["timestamp"] == datetime(2026, 1, 1, 9, 16)

    def test_date_range_filters_rows(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Only rows within the date range should be returned."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        filtered = loader._filter_dates(
            dataframe=dataframe,
            start_date=datetime(2026, 1, 1, 9, 16),
            end_date=datetime(2026, 1, 1, 9, 16),
        )

        assert len(filtered) == 1
        assert filtered.iloc[0]["timestamp"] == datetime(2026, 1, 1, 9, 16)

    def test_date_range_with_no_matching_rows_raises_exception(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Filtering outside the available date range should raise EmptyDataSourceError."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        with pytest.raises(
        EmptyDataSourceError,
        match="No historical data available for the requested date range.",
    ):
            loader._filter_dates(
            dataframe=dataframe,
            start_date=datetime(2026, 1, 2, 9, 15),
            end_date=datetime(2026, 1, 2, 9, 16),
        )
            
            class TestBuildHistoricalCandles:
                """Unit tests for _build_historical_candles()."""

    def test_builds_historical_candles_successfully(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
        expected_historical_candles: HistoricalCandles,
    ) -> None:
        """Validated dataframe should be converted into HistoricalCandles."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        historical_candles = loader._build_historical_candles(
            dataframe=dataframe,
            instrument_key="NSE_INDEX|Nifty 50",
            interval="1minute",
        )

        assert historical_candles == expected_historical_candles

    def test_candles_are_stored_as_tuple(
        self,
        loader: BacktestDataLoader,
        valid_dataframe: pd.DataFrame,
    ) -> None:
        """Historical candles should be stored as an immutable tuple."""

        dataframe = valid_dataframe.copy()

        loader._validate_rows(dataframe)

        historical_candles = loader._build_historical_candles(
        dataframe=dataframe,
        instrument_key="NSE_INDEX|Nifty 50",
        interval="1minute",
    )

        assert isinstance(historical_candles.candles, tuple)
        assert len(historical_candles.candles) == 3

class TestLoad:
    """Integration tests for load()."""

    def test_load_returns_historical_candles(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
        expected_historical_candles: HistoricalCandles,
    ) -> None:
        """A valid CSV should be loaded successfully."""

        historical_candles = loader.load(
            file_path=valid_csv,
            instrument_key="NSE_INDEX|Nifty 50",
            interval="1minute",
        )

        assert historical_candles == expected_historical_candles

    def test_load_applies_start_date_filter(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
    ) -> None:
        """load() should apply the start_date filter."""

        historical_candles = loader.load(
            file_path=valid_csv,
            instrument_key="NSE_INDEX|Nifty 50",
            interval="1minute",
            start_date=datetime(2026, 1, 1, 9, 16),
    )

        assert len(historical_candles.candles) == 2
        assert historical_candles.candles[0].timestamp == datetime(2026, 1, 1, 9, 16)
        assert historical_candles.candles[1].timestamp == datetime(2026, 1, 1, 9, 17)

    def test_load_applies_end_date_filter(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
    ) -> None:
        """load() should apply the end_date filter."""

        historical_candles = loader.load(
            file_path=valid_csv,
            instrument_key="NSE_INDEX|Nifty 50",
            interval="1minute",
            end_date=datetime(2026, 1, 1, 9, 16),
    )

        assert len(historical_candles.candles) == 2
        assert historical_candles.candles[0].timestamp == datetime(2026, 1, 1, 9, 15)
        assert historical_candles.candles[1].timestamp == datetime(2026, 1, 1, 9, 16)

    def test_load_applies_date_range_filter(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
    ) -> None:
        """load() should apply both start_date and end_date filters."""

        historical_candles = loader.load(
            file_path=valid_csv,
            instrument_key="NSE_INDEX|Nifty 50",
            interval="1minute",
            start_date=datetime(2026, 1, 1, 9, 16),
            end_date=datetime(2026, 1, 1, 9, 16),
    )

        assert len(historical_candles.candles) == 1
        assert historical_candles.candles[0].timestamp == datetime(2026, 1, 1, 9, 16)

    def test_load_raises_exception_when_date_range_has_no_records(
        self,
        loader: BacktestDataLoader,
        valid_csv: Path,
    ) -> None:
        """load() should raise when no records match the requested date range."""

        with pytest.raises(
            EmptyDataSourceError,
            match="No historical data available for the requested date range.",
    ):
            loader.load(
                file_path=valid_csv,
                instrument_key="NSE_INDEX|Nifty 50",
                interval="1minute",
                start_date=datetime(2026, 1, 2, 9, 15),
                end_date=datetime(2026, 1, 2, 9, 16),
        )