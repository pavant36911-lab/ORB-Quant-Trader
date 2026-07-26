from market.collected_data import CollectedData


class PcrAnalyzer:

    def analyze(
        self,
        collected_data: CollectedData,
    ) -> float:

        if collected_data.option_chain is None:
            return 0.0

        return collected_data.option_chain.pcr