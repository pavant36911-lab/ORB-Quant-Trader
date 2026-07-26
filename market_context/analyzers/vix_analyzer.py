from market.collected_data import CollectedData


class VixAnalyzer:

    def analyze(
        self,
        collected_data: CollectedData,
    ) -> float:

        if collected_data.vix is None:
            return 0.0

        return collected_data.vix.value