"""
Integration Test

Decision Manager
"""

from tests.test_factory import QDETestFactory

from tests.test_printer import (
    print_indicator_snapshot,
    print_market_context_snapshot,
    print_evidence_snapshot,
    print_decision_snapshot,
)

from tests.test_assertions import (
    assert_not_none,
    assert_gate_exists,
    assert_evidence_exists,
    assert_reasons_exist,
)

print("=" * 70)
print("Decision Manager Test")
print("=" * 70)

# ============================================================
# Factory
# ============================================================

factory = QDETestFactory()

# ============================================================
# Build Snapshots
# ============================================================

indicator_snapshot = factory.indicator_snapshot

market_context_snapshot = factory.market_context_snapshot

evidence_snapshot = factory.evidence_snapshot

decision_snapshot = factory.decision_snapshot

# ============================================================
# Assertions
# ============================================================

assert_not_none(
    indicator_snapshot,
    "Indicator Snapshot",
)

assert_not_none(
    market_context_snapshot,
    "Market Context Snapshot",
)

assert_not_none(
    evidence_snapshot,
    "Evidence Snapshot",
)

assert_not_none(
    decision_snapshot,
    "Decision Snapshot",
)

assert_gate_exists(
    decision_snapshot,
)

assert_evidence_exists(
    decision_snapshot,
)

assert_reasons_exist(
    decision_snapshot,
)

# ============================================================
# Output
# ============================================================

print_indicator_snapshot(
    indicator_snapshot,
)

print_market_context_snapshot(
    market_context_snapshot,
)

print_evidence_snapshot(
    evidence_snapshot,
)

print_decision_snapshot(
    decision_snapshot,
)

print()

print("✅ DecisionManager Test Passed")