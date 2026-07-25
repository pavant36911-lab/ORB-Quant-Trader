"""
Execution Simulator

Responsible for simulating a trade from entry until exit.

Responsibilities
----------------
- Validate entry execution
- Simulate trade lifecycle
- Produce completed BacktestTrade

The simulator is intentionally strategy-agnostic.
It only executes the trade defined by RiskPlan.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from backtesting.execution_input import ExecutionInput
from backtesting.models.backtest_trade import BacktestTrade
from backtesting.models.execution_result import ExecutionResult
from backtesting.exit_reason import ExitReason
from backtesting.models.trade_result import TradeResult
from decision.decision import DecisionDirection
from risk.risk_plan import RiskPlan


# ==========================================================
# Internal Models
# ==========================================================

@dataclass(frozen=True)
class EntryResult:
    """
    Represents a successfully executed entry.
    """

    candle_index: int
    entry_time: datetime
    entry_price: float


# ==========================================================
# Execution Simulator
# ==========================================================

class ExecutionSimulator:
    """
    Simulates execution of a single trade.

    Flow

        simulate()
              │
              ▼
        _find_entry()
              │
              ▼
        _find_exit()
              │
              ▼
        _build_trade()
              │
              ▼
         TradeResult
    """

    def simulate(
        self,
        execution_input: ExecutionInput,
    ) -> Optional[TradeResult]:
        """
        Simulate a complete trade.

        Returns
        -------
        TradeResult
            Completed trade.

        None
            Entry price was never reached.
        """

        entry_result = self._find_entry(execution_input)

        if entry_result is None:
            return None

        execution_result = self._find_exit(
            execution_input,
            entry_result,
        )

        trade = self._build_trade(
            execution_input,
            entry_result,
            execution_result,
        )

        return TradeResult(trade=trade)

    # ======================================================
    # Entry
    # ======================================================

    def _find_entry(
        self,
        execution_input: ExecutionInput,
    ) -> Optional[EntryResult]:
        """
        Find the first candle where the planned entry
        price was actually traded.

        Entry starts from the candle AFTER the signal candle.

        If entry never occurs, return None.
        """

        historical_candles = execution_input.historical_candles
        risk_plan = execution_input.risk_plan

        candles = historical_candles.candles

        start_index = execution_input.entry_candle_index + 1

        if start_index >= len(candles):
            return None

        entry_price = risk_plan.entry_price

        for candle_index in range(start_index, len(candles)):

            candle = candles[candle_index]

            #
            # Entry is considered filled if
            # the planned entry price traded
            # anywhere inside the candle.
            #

            if candle.low <= entry_price <= candle.high:

                return EntryResult(
                    candle_index=candle_index,
                    entry_time=candle.timestamp,
                    entry_price=entry_price,
                )

        return None

    # ======================================================
    # Exit
    # ======================================================

    def _find_exit(
        self,
        execution_input: ExecutionInput,
        entry_result: EntryResult,
    ) -> ExecutionResult:
        """
        Simulate trade exit from the entry candle onward.

        Rules
        -----
        1. Gap Stop Loss
        2. Gap Target
        3. Same-candle Stop Loss priority
        4. Intraday Target
        5. End Of Day Exit
        """

        candles = execution_input.historical_candles.candles
        risk_plan = execution_input.risk_plan

        direction = risk_plan.direction

        stop_loss = risk_plan.stop_loss
        target = risk_plan.target_1

        for candle_index in range(
            entry_result.candle_index,
            len(candles),
        ):

            candle = candles[candle_index]

            # ==============================================
            # BUY CALL
            # ==============================================

            if direction == DecisionDirection.BUY_CALL:

                #
                # Gap Stop
                #

                if candle.open <= stop_loss:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=candle.open,
                        exit_reason=ExitReason.STOP_LOSS,
                        exit_candle_index=candle_index,
                    )

                #
                # Gap Target
                #

                if candle.open >= target:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=target,
                        exit_reason=ExitReason.TARGET_1,
                        exit_candle_index=candle_index,
                    )

                #
                # Stop Loss
                #

                if candle.low <= stop_loss:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=stop_loss,
                        exit_reason=ExitReason.STOP_LOSS,
                        exit_candle_index=candle_index,
                    )

                # ==============================================
                # Target
                # ==============================================

                if candle.high >= target:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=target,
                        exit_reason=ExitReason.TARGET_1,
                        exit_candle_index=candle_index,
                    )

            # ==============================================
            # BUY PUT
            # ==============================================

            elif direction == DecisionDirection.BUY_PUT:

                #
                # Gap Stop
                #

                if candle.open >= stop_loss:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=candle.open,
                        exit_reason=ExitReason.STOP_LOSS,
                        exit_candle_index=candle_index,
                    )

                #
                # Gap Target
                #

                if candle.open <= target:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=target,
                        exit_reason=ExitReason.TARGET_1,
                        exit_candle_index=candle_index,
                    )

                #
                # Stop Loss
                #

                if candle.high >= stop_loss:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=stop_loss,
                        exit_reason=ExitReason.STOP_LOSS,
                        exit_candle_index=candle_index,
                    )

                #
                # Target
                #

                if candle.low <= target:

                    return ExecutionResult(
                        exit_time=candle.timestamp,
                        exit_price=target,
                        exit_reason=ExitReason.TARGET_1,
                        exit_candle_index=candle_index,
                    )

        # ==============================================
        # End Of Day Exit
        # ==============================================

        last_candle = candles[-1]

        return ExecutionResult(
            exit_time=last_candle.timestamp,
            exit_price=last_candle.close,
            exit_reason=ExitReason.END_OF_DAY,
            exit_candle_index=len(candles) - 1,
        )
    # ======================================================
    # Trade Builder
    # ======================================================

    def _build_trade(
        self,
        execution_input: ExecutionInput,
        entry_result: EntryResult,
        execution_result: ExecutionResult,
    ) -> BacktestTrade:
        """
        Build a completed BacktestTrade.
        """

        risk_plan = execution_input.risk_plan

        pnl = self._calculate_pnl(
            risk_plan=risk_plan,
            exit_price=execution_result.exit_price,
        )

        r_multiple = self._calculate_r_multiple(
            pnl=pnl,
            risk_plan=risk_plan,
        )

        holding_candles = (
            execution_result.exit_candle_index
            - entry_result.candle_index
        )

        return BacktestTrade(
            trade_date=entry_result.entry_time.date(),

            strategy=risk_plan.strategy,
            direction=risk_plan.direction,

            entry_candle_index=entry_result.candle_index,
            entry_time=entry_result.entry_time,
            entry_price=entry_result.entry_price,

            initial_stop_loss=risk_plan.stop_loss,
            initial_target_1=risk_plan.target_1,
            initial_target_2=risk_plan.target_2,

            quantity=risk_plan.quantity,

            exit_candle_index=execution_result.exit_candle_index,
            exit_time=execution_result.exit_time,
            exit_price=execution_result.exit_price,
            exit_reason=execution_result.exit_reason,

            pnl=pnl,
            r_multiple=r_multiple,

            holding_candles=holding_candles,
        )

    # ======================================================
    # Calculations
    # ======================================================

    def _calculate_pnl(
        self,
        risk_plan: RiskPlan,
        exit_price: float,
    ) -> float:
        """
        Calculate trade profit/loss.
        """

        if risk_plan.direction == DecisionDirection.BUY_CALL:
            return (
                exit_price
                - risk_plan.entry_price
            ) * risk_plan.quantity

        if risk_plan.direction == DecisionDirection.BUY_PUT:
            return (
                risk_plan.entry_price
                - exit_price
            ) * risk_plan.quantity

        raise ValueError(
            f"Unsupported direction: {risk_plan.direction}"
        )

    def _calculate_r_multiple(
        self,
        pnl: float,
        risk_plan: RiskPlan,
    ) -> float:
        """
        Calculate realised R multiple.

        R = Profit / Planned Risk
        """

        if risk_plan.risk_amount == 0:
            return 0.0

        return pnl / risk_plan.risk_amount