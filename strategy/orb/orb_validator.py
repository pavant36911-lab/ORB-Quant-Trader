"""
ORB Validator

Responsibility
--------------
Validate whether the current market context allows
an ORB trade.

Not Responsible
---------------
- Entry calculation
- Stop-loss calculation
- Target calculation
- Trade plan creation
"""

from market_context.market_context_snapshot import (
    SessionState,
    ORBState,
)


class ORBValidator:
    """
    Validates ORB trading conditions.
    """

    def validate(
        self,
        market_context_snapshot,
    ):
        """
        Validate ORB prerequisites.

        Returns
        -------
        tuple[bool, tuple[str, ...]]

        (
            is_valid,
            reasons,
        )
        """

        reasons = []

        # --------------------------------------------------
        # Session Validation
        # --------------------------------------------------

        if (
            market_context_snapshot.session
            != SessionState.ENTRY_WINDOW
        ):

            reasons.append(
                "Trading session is not in ENTRY_WINDOW."
            )

        # --------------------------------------------------
        # ORB Validation
        # --------------------------------------------------

        if (
            market_context_snapshot.orb_state
            == ORBState.NOT_FORMED
        ):

            reasons.append(
                "ORB has not formed."
            )

        # --------------------------------------------------
        # Result
        # --------------------------------------------------

        return (

            len(reasons) == 0,

            tuple(reasons),

        )