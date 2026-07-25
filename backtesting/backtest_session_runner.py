from market_analysis.market_analysis_pipeline import MarketAnalysisPipeline
from decision.decision_manager import DecisionManager
from strategy.strategy_manager import StrategyManager
from risk.risk_manager import RiskManager
from execution.execution_simulator import ExecutionSimulator

from market.historical_candles import HistoricalCandles

from execution.trade_result import TradeResult


class BacktestSessionRunner:

    def __init__(
        self,
        market_analysis_pipeline: MarketAnalysisPipeline,
        decision_manager: DecisionManager,
        strategy_manager: StrategyManager,
        risk_manager: RiskManager,
        execution_simulator: ExecutionSimulator,
    ) -> None:

        self._market_analysis_pipeline = market_analysis_pipeline

        self._decision_manager = decision_manager

        self._strategy_manager = strategy_manager

        self._risk_manager = risk_manager

        self._execution_simulator = execution_simulator

    def run(
        self,
        historical_candles: HistoricalCandles,
    ) -> list[TradeResult]:

        raise NotImplementedError