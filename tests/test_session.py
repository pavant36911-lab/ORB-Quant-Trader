from datetime import time

from market_context.session import SessionContext


test_times = [
    time(9, 10),
    time(9, 16),
    time(9, 25),
    time(9, 45),
    time(14, 10),
    time(14, 45),
    time(15, 31),
]

for t in test_times:

    session = SessionContext(t)

    print(f"\nTime : {t}")

    context = session.get_context()

    for key, value in context.items():
        print(f"{key:22}: {value}")