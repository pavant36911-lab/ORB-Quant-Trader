from datetime import datetime, time

from market.collected_data import CollectedData
from market_context.analyzers.vix_analyzer import VixAnalyzer
from market_context.analyzers.pcr_analyzer import PcrAnalyzer
from market.historical_candles import Candle
from market_context.market_context_snapshot import (
    MarketContextSnapshot,
    SessionState,
    MarketRegime,
    ORBState,
)

class MarketContextBuilder:

    def __init__(self):

        self._vix_analyzer = VixAnalyzer()
        self._pcr_analyzer = PcrAnalyzer()

    MARKET_OPEN = time(9, 15)
    ORB_END = time(9, 30)
    ENTRY_END = time(15, 15)
    FORCE_EXIT = time(15, 25)
    MARKET_CLOSE = time(15, 30)

    REGIME_LOOKBACK = 20
    TREND_THRESHOLD_PERCENT = 1.0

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
            pcr=self._pcr_analyzer.analyze(collected_data),
            oi_bias=self._calculate_oi_bias(collected_data),
            vix=self._vix_analyzer.analyze(collected_data),
            expiry_day=self._calculate_expiry_day(collected_data),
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
    
    def _get_orb_candles(
        self,
        collected_data: CollectedData,
    ) -> tuple:

        return tuple(
            candle
            for candle in collected_data.historical_candles.candles
            if self.MARKET_OPEN <= candle.timestamp.time() < self.ORB_END
        )
    def _get_current_day_candles(
    self,
    collected_data: CollectedData,
) -> tuple[Candle, ...]:

        latest_date = (
            collected_data.historical_candles.candles[-1]
            .timestamp
            .date()
        )

        return tuple(
            candle
            for candle in collected_data.historical_candles.candles
            if candle.timestamp.date() == latest_date
        )

    def _get_previous_day_close(
    self,
    collected_data: CollectedData,
) -> float:

        current_day = (
            collected_data.historical_candles.candles[-1]
            .timestamp
            .date()
        )

        previous_day_candles = tuple(
            candle
            for candle in collected_data.historical_candles.candles
            if candle.timestamp.date() < current_day
        )

        if not previous_day_candles:
            return 0.0

        return previous_day_candles[-1].close

    def _calculate_regime(
        self,
        collected_data: CollectedData,
    ) -> MarketRegime:

        candles = collected_data.historical_candles.candles

        if len(candles) < self.REGIME_LOOKBACK:
            return MarketRegime.UNKNOWN

        lookback = candles[-self.REGIME_LOOKBACK:]

        highest_high = max(c.high for c in lookback)
        lowest_low = min(c.low for c in lookback)

        if lowest_low == 0:
            return MarketRegime.UNKNOWN

        range_percent = (
            (highest_high - lowest_low)
            / lowest_low
        ) * 100

        if range_percent >= self.TREND_THRESHOLD_PERCENT:
            return MarketRegime.TRENDING

        return MarketRegime.RANGING
    
    def _calculate_expiry_day(
        self,
        collected_data: CollectedData,
    ) -> bool:

        if not collected_data.option_expiry:
            return False

        latest_candle = collected_data.historical_candles.candles[-1]

        return (
            latest_candle.timestamp.date().isoformat()
            == collected_data.option_expiry
        )

    def _calculate_orb_state(
        self,
        collected_data: CollectedData,
    ) -> ORBState:

        if self._calculate_session(collected_data) == SessionState.ORB_FORMING:
            return ORBState.NOT_FORMED

        latest_close = collected_data.historical_candles.candles[-1].close

        orb_candles = self._get_orb_candles(collected_data)

        orb_high = max((c.high for c in orb_candles), default=0.0)
        orb_low = min((c.low for c in orb_candles), default=0.0)

        if latest_close > orb_high:
            return ORBState.BREAKOUT

        if latest_close < orb_low:
            return ORBState.BREAKDOWN

        return ORBState.FORMED

    def _calculate_orb_high(
        self,
        collected_data: CollectedData,
    ) -> float:

        if self._calculate_session(collected_data) == SessionState.ORB_FORMING:
            return 0.0

        orb_candles = self._get_orb_candles(collected_data)

        if not orb_candles:
            return 0.0

        return max(candle.high for candle in orb_candles)

    def _calculate_orb_low(
        self,
        collected_data: CollectedData,
    ) -> float:

        if self._calculate_session(collected_data) == SessionState.ORB_FORMING:
            return 0.0

        orb_candles = self._get_orb_candles(collected_data)

        if not orb_candles:
            return 0.0

        return min(candle.low for candle in orb_candles)

    def _calculate_gap_percent(
        self,
        collected_data: CollectedData,
    ) -> float:

        current_day = self._get_current_day_candles(collected_data)

        previous_close = self._get_previous_day_close(collected_data)

        if not current_day or previous_close == 0:
            return 0.0

        today_open = current_day[0].open

        return (
            (today_open - previous_close)
            / previous_close
        ) * 100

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