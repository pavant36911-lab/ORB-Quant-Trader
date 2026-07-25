"""
Custom exceptions for the backtesting module.

This module defines the exception hierarchy used throughout the
backtesting package. All backtesting-specific exceptions inherit
from ``BacktestingError`` to provide a common base for error handling.
"""


class BacktestingError(Exception):
    """
    Base exception for all backtesting-related errors.

    Catch this exception to handle any error originating from the
    backtesting package.
    """


class DataSourceNotFoundError(BacktestingError):
    """
    Raised when the requested historical data source cannot be found.

    Examples:
    - CSV file does not exist.
    - Database table is missing.
    - API endpoint returns 404.
    """


class EmptyDataSourceError(BacktestingError):
    """
    Raised when the historical data source contains no market data.

    Examples:
    - Empty CSV file.
    - API returns zero candles.
    - Database query returns no records.
    """


class InvalidHistoricalDataError(BacktestingError):
    """
    Raised when historical market data fails validation.

    Examples:
    - Missing required columns.
    - Duplicate timestamps.
    - Invalid OHLC values.
    - Non-numeric fields.
    - Corrupted records.
    """