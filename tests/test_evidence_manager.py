"""
Integration Test

Evidence Manager
"""

from tests.test_factory import QDETestFactory
from tests.test_printer import (
    print_indicator_snapshot,
    print_evidence_snapshot,
)
from tests.test_assertions import (
    assert_not_none,
)

print("=" * 70)
print("Evidence Manager Test")
print("=" * 70)

factory = QDETestFactory()

indicator_snapshot = factory.indicator_snapshot

evidence_snapshot = factory.evidence_snapshot

assert_not_none(
    indicator_snapshot,
    "Indicator Snapshot",
)

assert_not_none(
    evidence_snapshot,
    "Evidence Snapshot",
)

print_indicator_snapshot(
    indicator_snapshot,
)

print_evidence_snapshot(
    evidence_snapshot,
)

print()

print("✅ EvidenceManager Test Passed")