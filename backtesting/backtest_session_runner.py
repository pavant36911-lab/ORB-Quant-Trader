from datetime import datetime

from market_analysis.market_analysis_pipeline import MarketAnalysisPipeline
from decision.decision_manager import DecisionManager
from strategy.strategy_manager import StrategyManager
from risk.risk_manager import RiskManager
from backtesting.execution_simulator import ExecutionSimulator

from market.historical_candles import Candle, HistoricalCandles

from backtesting.models.trade_result import TradeResult

from market_context.builder import MarketContextBuilder

from market.collected_data import CollectedData
from market.price_quote import PriceQuote
from market.option_chain_snapshot import OptionChainSnapshot
from market.vix_snapshot import VIXSnapshot
from market.news_snapshot import NewsSnapshot
from market.institutional_snapshot import InstitutionalSnapshot
from market.global_market_snapshot import GlobalMarketSnapshot
from market.macro_snapshot import MacroSnapshot

from strategy.strategy_input import StrategyInput

from risk.risk_input import RiskInput

from backtesting.execution_input import ExecutionInput


class BacktestSessionRunner:
    """
    Orchestrates one full backtest session.

    Pipeline (per candle)
    ----------------------
    CollectedData
        -> MarketContextBuilder
        -> MarketAnalysisPipeline
        -> DecisionManager
        -> StrategyManager
        -> RiskManager
        -> ExecutionSimulator

    Not Responsible
    ----------------
    - Historical data loading
    - Journaling / reporting
    - Live data collection
    """

    def __init__(
        self,
        market_context_builder: MarketContextBuilder,
        market_analysis_pipeline: MarketAnalysisPipeline,
        decision_manager: DecisionManager,
        strategy_manager: StrategyManager,
        risk_manager: RiskManager,
        execution_simulator: ExecutionSimulator,
    ) -> None:

        self._market_context_builder = market_context_builder

        self._market_analysis_pipeline = market_analysis_pipeline

        self._decision_manager = decision_manager

        self._strategy_manager = strategy_manager

        self._risk_manager = risk_manager

        self._execution_simulator = execution_simulator

    def run(
        self,
        historical_candles: HistoricalCandles,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
        initial_capital: float,
        risk_percent: float,
    ) -> list[TradeResult]:
        """
        Run a backtest over a sequence of candles, spanning any number
        of trading days.

        A fixed VIX snapshot and option chain snapshot are used for
        every candle in this run - real historical VIX/option-chain
        data is not wired in yet. News, institutional, global market,
        and macro data are defaulted to neutral/empty snapshots.

        At most one trade is taken per trading day. The daily loss
        counter (used by the Risk Engine) resets whenever the
        calendar date changes.

        Parameters
        ----------
        historical_candles
            The candles to replay - can span one day or many.

        vix_snapshot
            A single VIX snapshot held constant for the whole run.

        option_chain_snapshot
            A single option chain snapshot held constant for the
            whole run.

        initial_capital
            Starting capital, carried forward and updated as trades
            close across the whole run.

        risk_percent
            Risk percent per trade, passed to the Risk Engine.

        Returns
        -------
        list[TradeResult]
            Every trade simulated during the run, in order.
        """

        candles = historical_candles.candles

        trade_results: list[TradeResult] = []

        available_capital = initial_capital

        daily_loss = 0.0

        current_day = None

        traded_today = False

        candle_index = 0

        while candle_index < len(candles):

            current_candle = candles[candle_index]

            candle_day = current_candle.timestamp.date()

            # A new trading day has started - reset the daily loss
            # counter and allow a new entry today.
            if candle_day != current_day:

                current_day = candle_day

                daily_loss = 0.0

                traded_today = False

            # Only one trade per day - skip straight to the next
            # candle once today's trade has been taken.
            if traded_today:

                candle_index += 1

                continue

            window_candles = candles[: candle_index + 1]

            window_historical_candles = HistoricalCandles(
                instrument_key=historical_candles.instrument_key,
                interval=historical_candles.interval,
                candles=window_candles,
            )

            collected_data = self._build_collected_data(
                current_candle,
                window_historical_candles,
                vix_snapshot,
                option_chain_snapshot,
            )

            # ======================================================
            # Market Context
            # ======================================================

            market_context_snapshot = self._market_context_builder.build(
                collected_data,
            )

            # ======================================================
            # Market Analysis
            #
            # Indicators (e.g. rolling volume average, EMA50) require a
            # minimum amount of history before they can be computed and
            # raise ValueError when there isn't enough yet. Early
            # candles in the session (before that history has
            # accumulated) are skipped rather than crashing the run.
            # ======================================================

            try:

                evidence_snapshot = self._market_analysis_pipeline.analyze(
                    collected_data,
                )

            except ValueError:

                candle_index += 1

                continue

            # ======================================================
            # Decision
            # ======================================================

            decision_snapshot = self._decision_manager.evaluate(
                evidence_snapshot,
                market_context_snapshot,
            )

            # ======================================================
            # Strategy
            # ======================================================

            strategy_input = StrategyInput(
                collected_data=collected_data,
                market_context_snapshot=market_context_snapshot,
                decision_snapshot=decision_snapshot,
            )

            trade_plan = self._strategy_manager.create_trade_plan(
                strategy_input,
            )

            if not trade_plan.valid:

                candle_index += 1

                continue

            # ======================================================
            # Risk
            # ======================================================

            risk_input = RiskInput(
                trade_plan=trade_plan,
                available_capital=available_capital,
                risk_percent=risk_percent,
                current_exposure=0.0,
                daily_loss=daily_loss,
            )

            risk_plan = self._risk_manager.evaluate(risk_input)

            if not risk_plan.valid:

                candle_index += 1

                continue

            # ======================================================
            # Execution
            #
            # Bound the candles to the end of today. Without this,
            # entry/exit search could roll past midnight and resolve
            # a trade using a later day's unrelated price action.
            # ======================================================

            day_end_index = candle_index

            while (
                day_end_index + 1 < len(candles)
                and candles[day_end_index + 1].timestamp.date() == candle_day
            ):

                day_end_index += 1

            day_bounded_candles = candles[: day_end_index + 1]

            day_bounded_historical_candles = HistoricalCandles(
                instrument_key=historical_candles.instrument_key,
                interval=historical_candles.interval,
                candles=day_bounded_candles,
            )

            execution_input = ExecutionInput(
                historical_candles=day_bounded_historical_candles,
                entry_candle_index=candle_index,
                risk_plan=risk_plan,
            )

            trade_result = self._execution_simulator.simulate(
                execution_input,
            )

            if trade_result is None:

                candle_index += 1

                continue

            trade_results.append(trade_result)

            traded_today = True

            # ======================================================
            # Update Session State
            # ======================================================

            available_capital += trade_result.trade.pnl

            if trade_result.trade.pnl < 0:

                daily_loss += abs(trade_result.trade.pnl)

            # Skip past this trade - no new entries while "in" it.
            candle_index = trade_result.trade.exit_candle_index + 1

        return trade_results

    def _build_collected_data(
        self,
        current_candle: Candle,
        window_historical_candles: HistoricalCandles,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> CollectedData:
        """
        Build a CollectedData snapshot for one candle.

        Uses the fixed VIX and option chain snapshots for the whole
        session. News, institutional, global market, and macro data
        are defaulted to neutral/empty - not wired to real historical
        sources yet.
        """

        timestamp = current_candle.timestamp

        price_quote = PriceQuote(
            instrument_key=window_historical_candles.instrument_key,
            last_price=current_candle.close,
            timestamp=timestamp,
            open=current_candle.open,
            high=current_candle.high,
            low=current_candle.low,
            close=current_candle.close,
            volume=current_candle.volume,
        )

        news_snapshot = NewsSnapshot(
            timestamp=timestamp,
            source="none",
            articles=(),
        )

        institutional_snapshot = InstitutionalSnapshot(
            timestamp=timestamp,
            trading_date=timestamp.date(),
            fii_buy=0.0,
            fii_sell=0.0,
            fii_net=0.0,
            dii_buy=0.0,
            dii_sell=0.0,
            dii_net=0.0,
        )

        global_market_snapshot = GlobalMarketSnapshot(
            timestamp=timestamp,
            indices=(),
        )

        macro_snapshot = MacroSnapshot(
            timestamp=timestamp,
            events=(),
        )

        return CollectedData(
            price_quote=price_quote,
            historical_candles=window_historical_candles,
            option_chain=option_chain_snapshot,
            vix=vix_snapshot,
            institutional=institutional_snapshot,
            news=news_snapshot,
            global_market=global_market_snapshot,
            macro=macro_snapshot,
            option_expiry=option_chain_snapshot.expiry,
        )