from datetime import datetime

from market.macro_snapshot import (
    MacroEvent,
    MacroSnapshot,
)


snapshot = MacroSnapshot(
    timestamp=datetime.now(),

    events=(
        MacroEvent(
            event="US CPI",

            country="USA",

            event_time=datetime.now(),

            actual="3.2%",

            forecast="3.1%",

            previous="3.0%",

            importance="High",
        ),
        MacroEvent(
            event="RBI Monetary Policy",

            country="India",

            event_time=datetime.now(),

            actual=None,

            forecast=None,

            previous=None,

            importance="High",
        ),
    ),
)

print()
print(snapshot)

assert len(snapshot.events) == 2

assert snapshot.events[0].country == "USA"

print("\n✅ MacroSnapshot Test Passed")