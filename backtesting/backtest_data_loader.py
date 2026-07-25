"""
Historical market data loader for the backtesting module.

This module is responsible for loading historical market data from an
external data source, validating its integrity, and converting it into
immutable HistoricalCandles objects for use by the production Trading
Decision Engine.

The loader performs only data loading and validation. It does not
calculate indicators, make trading decisions, or simulate executions.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pandas as pd
import numpy as np
from pandas.errors import EmptyDataError, ParserError

from market.historical_candles import (
    Candle,
    HistoricalCandles,
)
from backtesting.exceptions import (
    DataSourceNotFoundError,
    EmptyDataSourceError,
    InvalidHistoricalDataError,
)


class BacktestDataLoader:
    """
    Loads historical market data for backtesting.

    This class is intentionally stateless. Each call to ``load()``
    operates independently and returns a new immutable
    ``HistoricalCandles`` object.

    Responsibilities
    ----------------
    - Read historical data
    - Validate dataset integrity
    - Filter data by date range
    - Build HistoricalCandles

    Non-Responsibilities
    --------------------
    - Indicator calculation
    - Strategy execution
    - Trade simulation
    - Performance reporting
    """

    TIMESTAMP_COLUMN: str = "timestamp"
    OPEN_COLUMN: str = "open"
    HIGH_COLUMN: str = "high"
    LOW_COLUMN: str = "low"
    CLOSE_COLUMN: str = "close"
    VOLUME_COLUMN: str = "volume"

    REQUIRED_COLUMNS: frozenset[str] = frozenset(
        {
            TIMESTAMP_COLUMN,
            OPEN_COLUMN,
            HIGH_COLUMN,
            LOW_COLUMN,
            CLOSE_COLUMN,
            VOLUME_COLUMN,
        }
    )

    def load(
        self,
        file_path: Path,
        instrument_key: str,
        interval: str,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> HistoricalCandles:
        """
        Load historical candles from a data source.
        """
        dataframe = self._read_csv(file_path)

        self._validate_columns(dataframe)
        self._validate_rows(dataframe)
        self._validate_duplicates(dataframe)

        dataframe = self._filter_dates(
            dataframe,
            start_date,
            end_date,
        )

        return self._build_historical_candles(
            dataframe,
            instrument_key,
            interval,
        )

    def _read_csv(self, file_path: Path) -> pd.DataFrame:
        """
        Read historical market data from a CSV file.

        Parameters
        ----------
        file_path
            Path to the historical CSV file.

        Returns
        -------
        pd.DataFrame
            Raw historical market data.

        Raises
        ------
        DataSourceNotFoundError
            If the CSV file does not exist.

        EmptyDataSourceError
            If the CSV exists but contains no data rows.

        InvalidHistoricalDataError
            If the CSV cannot be parsed.
        """
        if not file_path.exists():
            raise DataSourceNotFoundError(
                f"Historical data file not found: {file_path}"
            )

        try:
            dataframe = pd.read_csv(file_path)

        except EmptyDataError as exc:
            raise EmptyDataSourceError(
                f"Historical data file is empty: {file_path}"
            ) from exc

        except ParserError as exc:
            raise InvalidHistoricalDataError(
                f"Unable to parse CSV file: {file_path}"
            ) from exc

        except OSError as exc:
            raise InvalidHistoricalDataError(
                f"Unable to read historical data file: {file_path}"
            ) from exc

        if dataframe.empty:
            raise EmptyDataSourceError(
                f"Historical data file contains no records: {file_path}"
            )

        return dataframe

    def _validate_columns(self, dataframe: pd.DataFrame) -> None:
        """
        Validate that the required columns exist.

        Raises
        ------
        InvalidHistoricalDataError
            If one or more required columns are missing.
        """
        missing_columns = self.REQUIRED_COLUMNS - set(dataframe.columns)

        if missing_columns:
            raise InvalidHistoricalDataError(
                "Missing required columns: "
                f"{', '.join(sorted(missing_columns))}"
            )

    def _validate_rows(self, dataframe: pd.DataFrame) -> None:
        """
        Validate and normalize row-level market data.

        This method converts the raw CSV values into the expected data types
        and validates the integrity of every candle.

        Raises
        ------
        InvalidHistoricalDataError
            If any row contains invalid market data.
        """

        if dataframe.isnull().any().any():
            raise InvalidHistoricalDataError(
                "Historical data contains missing values."
            )

        try:
            dataframe[self.TIMESTAMP_COLUMN] = pd.to_datetime(
                dataframe[self.TIMESTAMP_COLUMN],
                errors="raise",
            )
        except Exception as exc:
            raise InvalidHistoricalDataError(
                "Invalid timestamp values found."
            ) from exc

        price_columns = (
            self.OPEN_COLUMN,
            self.HIGH_COLUMN,
            self.LOW_COLUMN,
            self.CLOSE_COLUMN,
        )

        for column in price_columns:
            try:
                dataframe[column] = pd.to_numeric(
                    dataframe[column],
                    errors="raise",
                )
            except Exception as exc:
                raise InvalidHistoricalDataError(
                    f"Invalid numeric values in '{column}'."
                ) from exc

        try:
            dataframe[self.VOLUME_COLUMN] = pd.to_numeric(
                dataframe[self.VOLUME_COLUMN],
                errors="raise",
            )
        except Exception as exc:
            raise InvalidHistoricalDataError(
                "Invalid volume values."
            ) from exc

        if not np.isfinite(dataframe[list(price_columns)].to_numpy()).all():
            raise InvalidHistoricalDataError(
                "Price columns contain non-finite values."
            )

        if not np.isfinite(dataframe[self.VOLUME_COLUMN].to_numpy()).all():
            raise InvalidHistoricalDataError(
                "Volume column contains non-finite values."
            )

        if (
            dataframe[list(price_columns)]
            <= 0
        ).any().any():
            raise InvalidHistoricalDataError(
                "Price values must be greater than zero."
            )

        if (dataframe[self.VOLUME_COLUMN] < 0).any():
            raise InvalidHistoricalDataError(
                "Volume cannot be negative."
            )

        if (
            dataframe[self.HIGH_COLUMN]
            < dataframe[self.OPEN_COLUMN]
        ).any():
            raise InvalidHistoricalDataError(
                "High price cannot be lower than open price."
            )

        if (
            dataframe[self.HIGH_COLUMN]
            < dataframe[self.CLOSE_COLUMN]
        ).any():
            raise InvalidHistoricalDataError(
                "High price cannot be lower than close price."
            )

        if (
            dataframe[self.LOW_COLUMN]
            > dataframe[self.OPEN_COLUMN]
        ).any():
            raise InvalidHistoricalDataError(
                "Low price cannot be greater than open price."
            )

        if (
            dataframe[self.LOW_COLUMN]
            > dataframe[self.CLOSE_COLUMN]
        ).any():
            raise InvalidHistoricalDataError(
                "Low price cannot be greater than close price."
            )

    def _validate_duplicates(self, dataframe: pd.DataFrame) -> None:
        """
        Validate that the historical dataset does not contain duplicate
        timestamps.

        Raises
        ------
        InvalidHistoricalDataError
            If duplicate timestamps are found.
        """
        duplicate_mask = dataframe[self.TIMESTAMP_COLUMN].duplicated()

        if not duplicate_mask.any():
            return

        duplicate_timestamps = (
            dataframe.loc[
                duplicate_mask,
                self.TIMESTAMP_COLUMN,
            ]
            .astype(str)
            .tolist()
        )

        DUPLICATE_PREVIEW_LIMIT = 10

        preview = duplicate_timestamps[:DUPLICATE_PREVIEW_LIMIT]

        message = (
            "Duplicate timestamps found in historical data:\n"
            + "\n".join(preview)
        )

        remaining = len(duplicate_timestamps) - DUPLICATE_PREVIEW_LIMIT

        if remaining > 0:
            message += (
                f"\n...and {remaining} more duplicate timestamp(s)."
            )

        raise InvalidHistoricalDataError(message)

    def _filter_dates(
        self,
        dataframe: pd.DataFrame,
        start_date: datetime | None,
        end_date: datetime | None,
    ) -> pd.DataFrame:
        """
        Filter historical market data by an optional date range.

        The filtering is inclusive:
            timestamp >= start_date
            timestamp <= end_date

        Parameters
        ----------
        dataframe
            Validated historical market data.

        start_date
            Optional inclusive lower bound.

        end_date
            Optional inclusive upper bound.

        Returns
        -------
        pd.DataFrame
            Filtered historical market data.

        Raises
        ------
        EmptyDataSourceError
            If no records remain after filtering.
        """
        mask = pd.Series(True, index=dataframe.index)

        if start_date is not None:
            mask &= (
                dataframe[self.TIMESTAMP_COLUMN] >= start_date
            )

        if end_date is not None:
            mask &= (
                dataframe[self.TIMESTAMP_COLUMN] <= end_date
            )

        filtered_dataframe = dataframe.loc[mask].copy()

        if filtered_dataframe.empty:
            raise EmptyDataSourceError(
                "No historical data available for the requested date range."
            )

        return filtered_dataframe

    def _build_historical_candles(
    self,
    dataframe: pd.DataFrame,
    instrument_key: str,
    interval: str,
) -> HistoricalCandles:
        """
        Build an immutable HistoricalCandles object from a validated
        DataFrame.

        Parameters
        ----------
        dataframe
            Validated and typed historical market data.

        instrument_key
            Instrument identifier.

        interval
            Candle interval.

        Returns
        -------
        HistoricalCandles
        """
        candles: list[Candle] = []

        for row in dataframe.itertuples(index=False):
            candles.append(
                Candle(
                    timestamp=row.timestamp,
                    open=float(row.open),
                    high=float(row.high),
                    low=float(row.low),
                    close=float(row.close),
                    volume=int(row.volume),
                )
            )

        return HistoricalCandles(
            instrument_key=instrument_key,
            interval=interval,
            candles=tuple(candles),
        )