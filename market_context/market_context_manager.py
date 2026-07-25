from datetime import date

from market_context.market_context_snapshot import (
    MarketContextSnapshot,
    SessionState,
    MarketRegime,
    ORBState,
)

from market_context.session import SessionContext
from market_context.orb import ORBContext
from market_context.gap import GapContext
from market_context.oi import OIContext
from market_context.regime import RegimeClassifier


class MarketContextManager:
    """
    Responsibility
    --------------
    Build one immutable MarketContextSnapshot.

    Inputs
    ------
    CollectedData
    IndicatorSnapshot (optional)

    Outputs
    -------
    MarketContextSnapshot

    Phase 5.1 — Completed:
        ✓ Session
        ✓ ORB
        ✓ Gap
        ✓ PCR
        ✓ OI Bias
        ✓ VIX
        ✓ Expiry Detection
        ✓ Regime Classification
    """

    def build(
        self,
        collected_data,
        indicator_snapshot=None,
    ) -> MarketContextSnapshot:

        # ==========================================================
        # Session
        # ==========================================================

        session_context = SessionContext.from_time()

        session_mapping = {
            "PRE_MARKET":       SessionState.PRE_MARKET,
            "ORB_INITIAL":      SessionState.ORB_FORMING,
            "ORB_FINAL":        SessionState.ORB_FORMING,
            "ENTRY":            SessionState.ENTRY_WINDOW,
            "EXIT_MANAGEMENT":  SessionState.POSITION_MANAGEMENT,
            "FORCE_EXIT":       SessionState.FORCE_EXIT,
            "CLOSED":           SessionState.CLOSED,
        }

        session = session_mapping.get(
            session_context.phase.name,
            SessionState.CLOSED,
        )

        # ==========================================================
        # ORB Context
        # ==========================================================

        orb_context = ORBContext.from_market(collected_data)

        orb_state = orb_context.state
        orb_high  = orb_context.high
        orb_low   = orb_context.low

        # ==========================================================
        # Market Regime
        # ==========================================================

        if indicator_snapshot is not None:

            regime_context = RegimeClassifier().classify(
                indicator_snapshot=indicator_snapshot,
                vix_value=collected_data.vix.value,
            )

            if regime_context.is_trending():
                regime = MarketRegime.TRENDING
            elif regime_context.is_ranging():
                regime = MarketRegime.RANGING
            else:
                regime = MarketRegime.UNKNOWN

        else:
            regime = MarketRegime.UNKNOWN

        # ==========================================================
        # Gap
        # ==========================================================

        gap_percent = GapContext.calculate(
            previous_close=collected_data.price_quote.close,
            open_price=collected_data.price_quote.open,
        )

        # ==========================================================
        # PCR
        # ==========================================================

        pcr = collected_data.option_chain.pcr

        # ==========================================================
        # OI Bias
        # ==========================================================

        oi_bias = OIContext.calculate(collected_data.option_chain)

        # ==========================================================
        # India VIX
        # ==========================================================

        vix = collected_data.vix.value

        # ==========================================================
        # Expiry Detection
        # ==========================================================

        expiry_day = (
            collected_data.option_chain.expiry
            == date.today().isoformat()
        )

        # ==========================================================
        # Snapshot
        # ==========================================================

        return MarketContextSnapshot(
            session=session,
            regime=regime,
            orb_state=orb_state,
            orb_high=orb_high,
            orb_low=orb_low,
            gap_percent=gap_percent,
            pcr=pcr,
            oi_bias=oi_bias,
            vix=vix,
            expiry_day=expiry_day,
        )