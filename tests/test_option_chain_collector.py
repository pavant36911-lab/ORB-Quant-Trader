from collectors.option_chain_collector import OptionChainCollector
from market.instruments import NIFTY_50


print("\nTesting Option Chain Collector...\n")

collector = OptionChainCollector()

snapshot = collector.collect(NIFTY_50)

print(f"Instrument : {snapshot.instrument_key}")
print(f"Expiry     : {snapshot.expiry}")
print(f"Spot Price : {snapshot.spot_price}")
print(f"PCR        : {snapshot.pcr}")
print(f"Strikes    : {len(snapshot.strikes)}")

first = snapshot.strikes[0]

print("\nFirst Strike")
print("------------------------")
print(f"Strike : {first.strike_price}")

print("\nCALL")
print(f"LTP    : {first.call.ltp}")
print(f"OI     : {first.call.oi}")
print(f"Volume : {first.call.volume}")
print(f"Delta  : {first.call.greeks.delta}")
print(f"IV     : {first.call.greeks.iv}")

print("\nPUT")
print(f"LTP    : {first.put.ltp}")
print(f"OI     : {first.put.oi}")
print(f"Volume : {first.put.volume}")
print(f"Delta  : {first.put.greeks.delta}")
print(f"IV     : {first.put.greeks.iv}")

assert len(snapshot.strikes) > 0

print("\n✅ OptionChainCollector Test Passed")