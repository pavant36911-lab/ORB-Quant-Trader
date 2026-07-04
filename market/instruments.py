"""
Instrument Keys used by QDE.

This module is responsible only for providing
instrument keys used across the project.
"""


def get_nifty_index():
    """
    Returns the instrument key for Nifty 50 Index.
    """
    return "NSE_INDEX|Nifty 50"


def get_banknifty_index():
    """
    Returns the instrument key for Nifty Bank Index.
    """
    return "NSE_INDEX|Nifty Bank"