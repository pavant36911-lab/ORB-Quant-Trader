"""
Integration Test

Indicator Manager
"""

from tests.test_factory import QDETestFactory
from tests.test_printer import print_indicator_snapshot
from tests.test_assertions import (
    assert_not_none,
)

print("=" * 70)
print("Indicator Manager Test")
print("=" * 70)

factory = QDETestFactory()

indicator_snapshot = factory.indicator_snapshot

assert_not_none(
    indicator_snapshot,
    "Indicator Snapshot",
)

print_indicator_snapshot(
    indicator_snapshot,
)

print()
print("✅ IndicatorManager Test Passed")