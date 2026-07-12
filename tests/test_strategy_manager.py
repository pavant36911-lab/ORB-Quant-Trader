"""
Strategy Manager Integration Test

Responsibility
--------------
Verify the complete Strategy Engine pipeline.

Pipeline
--------
CollectedData
    ↓
IndicatorManager
    ↓
MarketContextManager
    ↓
EvidenceManager
    ↓
DecisionManager
    ↓
StrategyManager
    ↓
TradePlan
"""

from tests.test_factory import QDETestFactory

from strategy.strategy_manager import StrategyManager
from strategy.strategy_input import StrategyInput

from tests.test_printer import (
    print_indicator_snapshot,
    print_market_context_snapshot,
    print_evidence_snapshot,
    print_decision_snapshot,
    print_section,
)


def print_trade_plan(plan):

    print_section("Trade Plan")

    print(f"Strategy        : {plan.strategy.name}")
    print(f"Direction       : {plan.direction.name}")
    print(f"Status          : {plan.status.name}")

    print()

    print(f"Entry           : {plan.entry_price:.2f}")
    print(f"Stop Loss       : {plan.stop_loss:.2f}")
    print(f"Target 1        : {plan.target_1:.2f}")
    print(f"Target 2        : {plan.target_2:.2f}")

    print()

    print(f"Risk Reward     : {plan.risk_reward:.2f}")

    print(f"Valid           : {plan.valid}")

    print()

    print("Reasons")

    for reason in plan.reasons:

        print(f" - {reason}")


if __name__ == "__main__":

    print_section("Strategy Manager Test")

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

    print()

    print("✅ StrategyManager Test Passed")