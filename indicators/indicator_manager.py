from market.collected_data import CollectedData
from market.indicator_snapshot import IndicatorSnapshot

from indicators.ema import calculate as calculate_ema
from indicators.rsi import calculate as calculate_rsi
from indicators.atr import calculate as calculate_atr
from indicators.macd import calculate as calculate_macd
from indicators.adx import calculate as calculate_adx
from indicators.vwap import calculate as calculate_vwap
from indicators.volume import calculate as calculate_volume


class IndicatorManager:
    """
    Responsibility:
        Compute all raw technical indicators from collected data.

    Not Responsible:
        - Evidence generation
        - Decision making
        - Trading execution
    """

    def calculate(
        self,
        collected_data: CollectedData,
    ) -> IndicatorSnapshot:

        candles = []

        for candle in collected_data.historical_candles.candles:

            candles.append(
                {
                    "time": candle.timestamp,
                    "open": candle.open,
                    "high": candle.high,
                    "low": candle.low,
                    "close": candle.close,
                    "volume": candle.volume,
                }
            )

        ema20 = calculate_ema(candles, 20)
        ema50 = calculate_ema(candles, 50)

        rsi = calculate_rsi(candles)

        atr = calculate_atr(candles)

        macd, signal, histogram = calculate_macd(candles)

        adx, plus_di, minus_di = calculate_adx(candles)

        vwap = calculate_vwap(candles)

        current_volume, average_volume, rvol = calculate_volume(
            candles
        )

        return IndicatorSnapshot(
            ema20=ema20,
            ema50=ema50,
            rsi=rsi,
            atr=atr,
            macd=macd,
            macd_signal=signal,
            macd_histogram=histogram,
            adx=adx,
            plus_di=plus_di,
            minus_di=minus_di,
            vwap=vwap,
            current_volume=current_volume,
            average_volume=average_volume,
            rvol=rvol,
        )