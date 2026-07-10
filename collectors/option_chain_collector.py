from datetime import datetime

from market.option_chain import (
    get_option_chain,
    get_option_contracts,
)

from market.option_chain_snapshot import (
    OptionChainSnapshot,
    OptionStrike,
    OptionLeg,
    OptionGreeks,
)


class OptionChainCollector:
    """
    Collects the latest option chain from Upstox
    and converts it into an immutable OptionChainSnapshot.
    """

    def _get_nearest_expiry(self, instrument_key: str) -> str:
        """
        Discover the nearest available expiry
        for the given instrument.
        """

        response = get_option_contracts(instrument_key)

        data = response.to_dict()["data"]

        expiries = sorted(
            {
                contract["expiry"].date()
                for contract in data
            }
        )

        return expiries[0].strftime("%Y-%m-%d")

    def _build_leg(self, leg_data) -> OptionLeg:
        """
        Convert one API option leg
        into an OptionLeg.
        """

        market = leg_data["market_data"]
        greeks = leg_data["option_greeks"]

        return OptionLeg(
            instrument_key=leg_data["instrument_key"],

            ltp=market["ltp"],

            volume=market["volume"],

            oi=int(market["oi"]),

            previous_oi=int(market["prev_oi"]),

            close_price=market["close_price"],

            bid_price=market["bid_price"],
            bid_quantity=market["bid_qty"],

            ask_price=market["ask_price"],
            ask_quantity=market["ask_qty"],

            greeks=OptionGreeks(
                iv=greeks["iv"],
                delta=greeks["delta"],
                gamma=greeks["gamma"],
                theta=greeks["theta"],
                vega=greeks["vega"],
            ),
        )

    def collect(
        self,
        instrument_key: str,
    ) -> OptionChainSnapshot:
        """
        Collect latest option chain.
        """

        expiry = self._get_nearest_expiry(
            instrument_key,
        )

        response = get_option_chain(
            instrument_key=instrument_key,
            expiry_date=expiry,
        )

        chain = response.to_dict()["data"]

        strikes = []

        for row in chain:

            strike = OptionStrike(
                strike_price=row["strike_price"],

                call=self._build_leg(
                    row["call_options"]
                ),

                put=self._build_leg(
                    row["put_options"]
                ),
            )

            strikes.append(strike)

        return OptionChainSnapshot(
            timestamp=datetime.now(),

            instrument_key=instrument_key,

            expiry=expiry,

            spot_price=chain[0]["underlying_spot_price"],

            pcr=chain[0]["pcr"],

            strikes=tuple(strikes),
        )