"""
Risk Manager Integration Test

Responsibility
--------------
Verify the complete Risk Engine pipeline.

Pipeline
--------
TradePlan
    ↓
RiskManager
    ↓
RiskPlan
"""

from tests.test_factory import QDETestFactory

from strategy.strategy_input import StrategyInput
from strategy.strategy_manager import StrategyManager

from risk.risk_input import RiskInput
from risk.risk_manager import RiskManager

from tests.test_printer import (
    print_section,
    print_trade_plan,
    print_decision_snapshot,
    print_market_context_snapshot,
    print_indicator_snapshot,
    print_evidence_snapshot,
)


def print_risk_plan(plan):

    print_section("Risk Plan")

    print(f"Strategy          : {plan.strategy.name}")
    print(f"Direction         : {plan.direction.name}")
    print(f"Status            : {plan.status.name}")
    print(f"Permission        : {plan.permission.name}")

    print()

    print(f"Quantity          : {plan.quantity}")
    print(f"Capital Required  : {plan.capital_required:.2f}")
    print(f"Risk Amount       : {plan.risk_amount:.2f}")

    print()

    print(f"Entry             : {plan.entry_price:.2f}")
    print(f"Stop Loss         : {plan.stop_loss:.2f}")
    print(f"Target 1          : {plan.target_1:.2f}")
    print(f"Target 2          : {plan.target_2:.2f}")

    print()

    print(f"Risk Reward       : {plan.risk_reward:.2f}")
    print(f"Valid             : {plan.valid}")

    print()

    print("Reasons")

    for reason in plan.reasons:

        print(f" - {reason}")


if __name__ == "__main__":

    print_section("Risk Manager Test")

    factory = QDETestFactory()

    collected_data = factory.collected_data

    indicator_snapshot = factory.indicator_snapshot

    market_context_snapshot = factory.market_context_snapshot

    evidence_snapshot = factory.evidence_snapshot

    decision_snapshot = factory.decision_snapshot

    strategy_input = StrategyInput(

        collected_data=collected_data,

        market_context_snapshot=market_context_snapshot,

        decision_snapshot=decision_snapshot,

    )

    trade_plan = StrategyManager().create_trade_plan(
        strategy_input
    )

    risk_input = RiskInput(

        trade_plan=trade_plan,

        available_capital=100000,

        risk_percent=1.0,

        current_exposure=0.0,

        daily_loss=0.0,

    )

    risk_plan = RiskManager().evaluate(
        risk_input
    )

    print_indicator_snapshot(indicator_snapshot)

    print_market_context_snapshot(
        market_context_snapshot
    )

    print_evidence_snapshot(
        evidence_snapshot
    )

    print_decision_snapshot(
        decision_snapshot
    )

    print_trade_plan(
        trade_plan
    )

    print_risk_plan(
        risk_plan
    )

    print()

    print("✅ RiskManager Test Passed")