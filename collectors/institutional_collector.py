from datetime import datetime

from market.institutional import (
    get_fii_data,
    get_dii_data,
)

from market.institutional_snapshot import (
    InstitutionalSnapshot,
)


class InstitutionalCollector:
    """
    Collects the latest FII/DII activity and converts
    it into an immutable InstitutionalSnapshot.
    """

    def collect(self) -> InstitutionalSnapshot:

        fii_response = get_fii_data().to_dict()
        dii_response = get_dii_data().to_dict()

        fii = fii_response["data"]["NSE_EQ|CASH"][0]
        dii = dii_response["data"]["NSE_EQ|CASH"][0]

        timestamp = datetime.fromtimestamp(
            fii["time_stamp"] / 1000
        )

        trading_date = timestamp.date()

        fii_buy = fii["buy_amount"]
        fii_sell = fii["sell_amount"]

        dii_buy = dii["buy_amount"]
        dii_sell = dii["sell_amount"]

        return InstitutionalSnapshot(
            timestamp=timestamp,
            trading_date=trading_date,

            fii_buy=fii_buy,
            fii_sell=fii_sell,
            fii_net=fii_buy - fii_sell,

            dii_buy=dii_buy,
            dii_sell=dii_sell,
            dii_net=dii_buy - dii_sell,
        )