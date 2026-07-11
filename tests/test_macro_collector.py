from collectors.macro_collector import MacroCollector


print("\nTesting Macro Collector...\n")

collector = MacroCollector()

snapshot = collector.collect()

print(snapshot)

print()

print("Events:", len(snapshot.events))

print()

for event in snapshot.events:

    print("--------------------------------")

    print("Event      :", event.event)
    print("Country    :", event.country)
    print("Time       :", event.event_time)
    print("Importance :", event.importance)

assert len(snapshot.events) > 0

print("\n✅ MacroCollector Test Passed")