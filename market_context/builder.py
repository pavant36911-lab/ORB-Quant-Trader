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
        latest_candle = collected_data.historical_candles.candles[-1]
        current_time = latest_candle.timestamp.time()

        if current_time < self.MARKET_OPEN:
            return SessionState.PRE_MARKET

        if current_time < self.ORB_END:
            return SessionState.ORB_FORMING

        if current_time < self.ENTRY_END:
            return SessionState.ENTRY_WINDOW

        if current_time < self.FORCE_EXIT:
            return SessionState.POSITION_MANAGEMENT

        if current_time < self.MARKET_CLOSE:
            return SessionState.FORCE_EXIT

        return SessionState.CLOSED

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