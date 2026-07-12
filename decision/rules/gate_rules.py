from typing import List

from decision.decision import GateResult
from market_context.market_context_snapshot import (
    SessionState,
    ORBState,
)


class GateRules:
    """
    Hard trading gates.

    Gate Rules are binary.

    PASS -> Continue to scoring.

    FAIL -> NO TRADE immediately.

    Gate Rules NEVER contribute to confidence.
    """

    def evaluate(
        self,
        market_context,
    ) -> List[GateResult]:

        results = []

        # ============================================================
        # Session Gate
        # ============================================================

        session_pass = (
            market_context.session == SessionState.ENTRY_WINDOW
        )

        results.append(
            GateResult(
                name="Trading Session",
                passed=session_pass,
                reason=(
                    "Entry window is active."
                    if session_pass
                    else "Trading session is not in entry window."
                ),
            )
        )

        # ============================================================
        # ORB Gate
        # ============================================================

        orb_pass = (
            market_context.orb_state in (
                ORBState.BREAKOUT,
                ORBState.BREAKDOWN,
            )
        )

        results.append(
            GateResult(
                name="ORB",
                passed=orb_pass,
                reason=(
                    "ORB breakout/breakdown confirmed."
                    if orb_pass
                    else "ORB setup not available."
                ),
            )
        )

        # ============================================================
        # VIX Gate
        # ============================================================

        vix_pass = market_context.vix <= 20.0

        results.append(
            GateResult(
                name="VIX",
                passed=vix_pass,
                reason=(
                    f"VIX {market_context.vix:.2f} within limit."
                    if vix_pass
                    else f"VIX {market_context.vix:.2f} too high."
                ),
            )
        )

        # ============================================================
        # Expiry Gate
        # ============================================================

        expiry_pass = not market_context.expiry_day

        results.append(
            GateResult(
                name="Expiry",
                passed=expiry_pass,
                reason=(
                    "Non-expiry day."
                    if expiry_pass
                    else "Expiry day trading blocked."
                ),
            )
        )

        return results