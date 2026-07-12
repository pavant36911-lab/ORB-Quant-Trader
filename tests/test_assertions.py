"""
QDE Test Assertions

Responsibility:
    Provide reusable assertions for all integration tests.

Not Responsible:
    - Building objects
    - Printing
    - Business logic
"""

from decision.decision import (
    DecisionDirection,
    TradePermission,
)


# ============================================================
# Generic
# ============================================================

def assert_not_none(value, name="Object"):

    assert value is not None, f"{name} should not be None."


def assert_positive(value, name="Value"):

    assert value >= 0, f"{name} should be >= 0."


# ============================================================
# Decision Assertions
# ============================================================

def assert_trade_blocked(snapshot):

    assert snapshot.blocked is True

    assert snapshot.permission == TradePermission.BLOCK

    assert snapshot.direction == DecisionDirection.NO_TRADE

    assert snapshot.confidence == 0.0


def assert_trade_allowed(snapshot):

    assert snapshot.blocked is False

    assert snapshot.permission == TradePermission.ALLOW


def assert_buy_call(snapshot):

    assert_trade_allowed(snapshot)

    assert snapshot.direction == DecisionDirection.BUY_CALL


def assert_buy_put(snapshot):

    assert_trade_allowed(snapshot)

    assert snapshot.direction == DecisionDirection.BUY_PUT


# ============================================================
# Scores
# ============================================================

def assert_scores(snapshot):

    assert_positive(snapshot.bull_score, "Bull Score")

    assert_positive(snapshot.bear_score, "Bear Score")

    assert_positive(snapshot.confidence, "Confidence")


# ============================================================
# Gates
# ============================================================

def assert_gate_exists(snapshot):

    assert len(snapshot.gate_results) > 0


def assert_evidence_exists(snapshot):

    assert len(snapshot.evidence_results) > 0


# ============================================================
# Reasons
# ============================================================

def assert_reasons_exist(snapshot):

    assert len(snapshot.reasons) > 0