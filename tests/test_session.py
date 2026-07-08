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

    session = SessionContext.from_time(t)

    print("\n----------------------------------------")
    print("Time                :", t)
    print("Phase               :", session.phase.name)
    print("Market Open         :", session.is_market_open())
    print("Can Open Position   :", session.can_open_new_position())
    print("Is ORB              :", session.is_orb())
    print("Is ORB Initial      :", session.is_orb_initial())
    print("Is ORB Final        :", session.is_orb_final())
    print("Exit Management     :", session.is_exit_management())
    print("Force Exit          :", session.is_force_exit())
    print("Closed              :", session.is_closed())