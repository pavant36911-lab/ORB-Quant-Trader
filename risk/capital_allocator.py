"""
Capital Allocator

Responsibility
--------------
Determine how much capital can be allocated to
the current trade.

Not Responsible
---------------
- Position sizing
- Risk calculation
- Trade validation
"""


from risk.risk_input import RiskInput


class CapitalAllocator:
    """
    Capital allocation for Phase 8 (v1).

    Current Rule
    ------------
    Allocate all available capital.

    Future
    ------
    - Portfolio allocation
    - Sector allocation
    - Volatility allocation
    """

    def allocate(
        self,
        risk_input: RiskInput,
    ) -> float:
        """
        Returns allocated capital.
        """

        return risk_input.available_capital