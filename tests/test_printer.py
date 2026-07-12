"""
QDE Test Printer

Responsibility:
    Pretty-print snapshots during integration tests.

Not Responsible:
    - Building objects
    - Assertions
    - Business logic
"""

from evidence.evidence import EvidenceDirection


# ============================================================
# Generic Helpers
# ============================================================

def print_section(title: str):

    print()

    print("=" * 70)

    print(title)

    print("=" * 70)


# ============================================================
# Indicator Snapshot
# ============================================================

def print_indicator_snapshot(snapshot):

    print_section("Indicator Snapshot")

    print(f"EMA20           : {snapshot.ema20:.2f}")
    print(f"EMA50           : {snapshot.ema50:.2f}")
    print(f"RSI             : {snapshot.rsi:.2f}")
    print(f"ATR             : {snapshot.atr:.2f}")
    print(f"MACD            : {snapshot.macd:.2f}")
    print(f"MACD Signal     : {snapshot.macd_signal:.2f}")
    print(f"MACD Histogram  : {snapshot.macd_histogram:.2f}")
    print(f"ADX             : {snapshot.adx:.2f}")
    print(f"+DI             : {snapshot.plus_di:.2f}")
    print(f"-DI             : {snapshot.minus_di:.2f}")
    print(f"VWAP            : {snapshot.vwap:.2f}")
    print(f"Current Volume  : {snapshot.current_volume}")
    print(f"Average Volume  : {snapshot.average_volume}")
    print(f"RVOL            : {snapshot.rvol:.2f}")


# ============================================================
# Market Context
# ============================================================

def print_market_context_snapshot(snapshot):

    print_section("Market Context")

    print(f"Session         : {snapshot.session.name}")
    print(f"Regime          : {snapshot.regime.name}")
    print(f"ORB State       : {snapshot.orb_state.name}")
    print(f"ORB High        : {snapshot.orb_high:.2f}")
    print(f"ORB Low         : {snapshot.orb_low:.2f}")
    print(f"Gap             : {snapshot.gap_percent:.2f}%")
    print(f"PCR             : {snapshot.pcr:.2f}")
    print(f"OI Bias         : {snapshot.oi_bias:.2f}")
    print(f"VIX             : {snapshot.vix:.2f}")
    print(f"Expiry          : {snapshot.expiry_day}")


# ============================================================
# Evidence Snapshot
# ============================================================

def print_evidence_snapshot(snapshot):

    print_section("Evidence Snapshot")

    evidence_list = [

        snapshot.ema,
        snapshot.rsi,
        snapshot.atr,
        snapshot.macd,
        snapshot.adx,
        snapshot.vwap,
        snapshot.volume,
        snapshot.market_context,
        snapshot.news,
        snapshot.institutional,
        snapshot.global_market,
        snapshot.macro,

    ]

    for evidence in evidence_list:

        print(

            f"{evidence.name:20}"

            f"{evidence.direction.name:12}"

            f"{evidence.strength.name:10}"

            f"{evidence.score:8.2f}"

        )


# ============================================================
# Gate Results
# ============================================================

def print_gate_results(results):

    print_section("Gate Results")

    for gate in results:

        status = "PASS" if gate.passed else "FAIL"

        print(

            f"{status:6}"

            f"{gate.name:20}"

            f"{gate.reason}"

        )


# ============================================================
# Evidence Results
# ============================================================

def print_evidence_results(results):

    print_section("Evidence Results")

    for evidence in results:

        direction = "-"

        if evidence.bull_score > evidence.bear_score:

            direction = "BULL"

        elif evidence.bear_score > evidence.bull_score:

            direction = "BEAR"

        print(

            f"{evidence.name:20}"

            f"{direction:8}"

            f"Bull={evidence.bull_score:<6}"

            f"Bear={evidence.bear_score:<6}"

        )


# ============================================================
# Decision Snapshot
# ============================================================

def print_decision_snapshot(snapshot):

    print_section("Decision")

    print(f"Direction       : {snapshot.direction.name}")
    print(f"Action          : {snapshot.action.name}")
    print(f"Permission      : {snapshot.permission.name}")
    print(f"Risk            : {snapshot.risk.name}")
    print(f"Blocked         : {snapshot.blocked}")

    if snapshot.blocked:

        print()

        print("Blocked By")

        for item in snapshot.blocked_by:

            print(f"  • {item}")

    print()

    print(f"Bull Score      : {snapshot.bull_score:.2f}")
    print(f"Bear Score      : {snapshot.bear_score:.2f}")
    print(f"Confidence      : {snapshot.confidence:.2f}")

    print_gate_results(snapshot.gate_results)

    print_evidence_results(snapshot.evidence_results)

    # ============================================================
# Trade Plan
# ============================================================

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

        # ============================================================
# Risk Plan
# ============================================================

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