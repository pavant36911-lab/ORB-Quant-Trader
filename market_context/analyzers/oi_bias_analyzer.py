from market.collected_data import CollectedData


class OIBiasAnalyzer:

    def analyze(
        self,
        collected_data: CollectedData,
    ) -> float:

        if collected_data.option_chain is None:
            return 0.0

        total_call_oi = sum(
            strike.call.oi
            for strike in collected_data.option_chain.strikes
        )

        total_put_oi = sum(
            strike.put.oi
            for strike in collected_data.option_chain.strikes
        )

        return total_put_oi - total_call_oi