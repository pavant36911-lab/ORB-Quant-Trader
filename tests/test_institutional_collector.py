from collectors.institutional_collector import InstitutionalCollector


print("\nTesting Institutional Collector...\n")

collector = InstitutionalCollector()

snapshot = collector.collect()

print(snapshot)

print()

print("Trading Date :", snapshot.trading_date)

print()

print("FII")
print("Buy :", snapshot.fii_buy)
print("Sell:", snapshot.fii_sell)
print("Net :", snapshot.fii_net)

print()

print("DII")
print("Buy :", snapshot.dii_buy)
print("Sell:", snapshot.dii_sell)
print("Net :", snapshot.dii_net)

assert snapshot.fii_buy > 0
assert snapshot.fii_sell > 0

assert snapshot.dii_buy > 0
assert snapshot.dii_sell > 0

print("\n✅ InstitutionalCollector Test Passed")