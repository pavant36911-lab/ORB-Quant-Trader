from datetime import datetime

from market.option_chain_snapshot import (
    OptionGreeks,
    OptionLeg,
    OptionStrike,
    OptionChainSnapshot,
)


call_leg = OptionLeg(
    instrument_key="NSE_FO|51203",

    ltp=2820.0,

    volume=195,

    oi=260,

    previous_oi=260,

    close_price=2713.80,

    bid_price=2640.85,
    bid_quantity=780,

    ask_price=2868.75,
    ask_quantity=390,

    greeks=OptionGreeks(
        iv=0.0,
        delta=1.0,
        gamma=0.0,
        theta=0.0,
        vega=0.0,
    ),
)


put_leg = OptionLeg(
    instrument_key="NSE_FO|51204",

    ltp=0.75,

    volume=3048110,

    oi=2919150,

    previous_oi=2540850,

    close_price=0.90,

    bid_price=0.75,
    bid_quantity=3250,

    ask_price=0.80,
    ask_quantity=650,

    greeks=OptionGreeks(
        iv=41.99,
        delta=-0.0023,
        gamma=0.0,
        theta=-0.9461,
        vega=0.1802,
    ),
)


strike = OptionStrike(
    strike_price=21400.0,

    call=call_leg,

    put=put_leg,
)


snapshot = OptionChainSnapshot(
    timestamp=datetime.now(),

    instrument_key="NSE_INDEX|Nifty 50",

    expiry="2026-07-14",

    spot_price=24206.90,

    pcr=11227.5,

    strikes=(strike,),
)


print()
print(snapshot)

assert snapshot.spot_price == 24206.90
assert snapshot.pcr == 11227.5
assert len(snapshot.strikes) == 1

assert snapshot.strikes[0].call.instrument_key == "NSE_FO|51203"
assert snapshot.strikes[0].put.instrument_key == "NSE_FO|51204"

assert snapshot.strikes[0].call.greeks.delta == 1.0
assert snapshot.strikes[0].put.greeks.iv == 41.99

print("\n✅ OptionChainSnapshot Test Passed")