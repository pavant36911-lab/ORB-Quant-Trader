from datetime import datetime

from market.macro import get_macro_events

from market.macro_snapshot import (
    MacroEvent,
    MacroSnapshot,
)


class MacroCollector:
    """
    Collects macro-economic events from configuration
    and converts them into an immutable MacroSnapshot.
    """

    def collect(self) -> MacroSnapshot:

        raw_events = get_macro_events()

        events = []

        for event in raw_events:

            events.append(
                MacroEvent(
                    event=event["event"],
                    country=event["country"],
                    event_time=datetime.fromisoformat(
                        event["event_time"]
                    ),
                    actual=event["actual"],
                    forecast=event["forecast"],
                    previous=event["previous"],
                    importance=event["importance"],
                )
            )

        return MacroSnapshot(
            timestamp=datetime.now(),
            events=tuple(events),
        )