from datetime import time

from market.collected_data import CollectedData
from market_context.market_context_snapshot import (
    MarketContextSnapshot,
    SessionState,
    MarketRegime,
    ORBState,
)


class MarketContextBuilder:

    MARKET_OPEN = time(9, 15)
    ORB_END = time(9, 30)
    ENTRY_END = time(15, 15)
    FORCE_EXIT = time(15, 25)
    MARKET_CLOSE = time(15, 30)

    def build(
        self,
        collected_data: CollectedData,
    ) -> MarketContextSnapshot:

        return MarketContextSnapshot(
            session=self._calculate_session(collected_data),
            regime=self._calculate_regime(collected_data),
            orb_state=self._calculate_orb_state(collected_data),
            orb_high=self._calculate_orb_high(collected_data),
            orb_low=self._calculate_orb_low(collected_data),
            gap_percent=self._calculate_gap_percent(collected_data),
            pcr=self._calculate_pcr(collected_data),
            oi_bias=self._calculate_oi_bias(collected_data),
            vix=self._calculate_vix(collected_data),
            expiry_day=self._is_expiry_day(collected_data),
        )
    def _calculate_session(
        self,
        collected_data: CollectedData,
    ) -> SessionState:

        return SessionState.PRE_MARKET
    
    def _calculate_regime(
        self,
        collected_data: CollectedData,
    ) -> MarketRegime:

        return MarketRegime.UNKNOWN

    def _calculate_orb_state(
        self,
        collected_data: CollectedData,
    ) -> ORBState:

        return ORBState.NOT_FORMED

    def _calculate_orb_high(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _calculate_orb_low(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _calculate_gap_percent(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _calculate_pcr(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _calculate_oi_bias(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _calculate_vix(
        self,
        collected_data: CollectedData,
    ) -> float:

        return 0.0

    def _is_expiry_day(
        self,
        collected_data: CollectedData,
    ) -> bool:

        return False