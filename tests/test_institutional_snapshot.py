from datetime import datetime, date

from market.institutional_snapshot import InstitutionalSnapshot


snapshot = InstitutionalSnapshot(
    timestamp=datetime.now(),

    trading_date=date.today(),

    fii_buy=15432.25,
    fii_sell=17210.40,
    fii_net=-1778.15,

    dii_buy=18235.90,
    dii_sell=16022.70,
    dii_net=2213.20,
)

print()
print(snapshot)

assert snapshot.fii_net == -1778.15
assert snapshot.dii_net == 2213.20

print("\n✅ InstitutionalSnapshot Test Passed")