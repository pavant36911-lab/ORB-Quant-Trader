from unittest.mock import Mock

from market_analysis.market_analysis_pipeline import MarketAnalysisPipeline


class TestMarketAnalysisPipeline:

    def setup_method(self):

        self.indicator_manager = Mock()

        self.evidence_manager = Mock()

        self.pipeline = MarketAnalysisPipeline(
            indicator_manager=self.indicator_manager,
            evidence_manager=self.evidence_manager,
        )

    def test_should_calculate_indicators_using_collected_data(self):

        collected_data = Mock()

        indicator_snapshot = Mock()

        self.indicator_manager.calculate.return_value = indicator_snapshot

        self.evidence_manager.evaluate.return_value = Mock()

        self.pipeline.analyze(collected_data)

        self.indicator_manager.calculate.assert_called_once_with(
            collected_data=collected_data,
        )

    def test_should_generate_evidence_using_collected_data_and_indicators(self):

        collected_data = Mock()

        indicator_snapshot = Mock()

        evidence_snapshot = Mock()

        self.indicator_manager.calculate.return_value = indicator_snapshot

        self.evidence_manager.evaluate.return_value = evidence_snapshot

        self.pipeline.analyze(collected_data)

        self.evidence_manager.evaluate.assert_called_once_with(
            collected_data=collected_data,
            indicator_snapshot=indicator_snapshot,
        )

    def test_should_return_evidence_snapshot(self):

        collected_data = Mock()

        indicator_snapshot = Mock()

        evidence_snapshot = Mock()

        self.indicator_manager.calculate.return_value = indicator_snapshot

        self.evidence_manager.evaluate.return_value = evidence_snapshot

        result = self.pipeline.analyze(collected_data)

        assert result is evidence_snapshot