"""
QDE Evidence Classification Service

Purpose:
    Provides a centralized mechanism for classifying
    evidence strength across all Evidence Providers.

Current Scope (Version 1.0):
    - Strength Classification

Future Scope:
    - Evidence Normalization
    - Statistical Classification
    - Confidence Scoring
"""


class EvidenceClassifier:
    """
    Central service responsible for classifying
    evidence produced by Evidence Providers.
    """

    def classify_strength(
        self,
        score,
        weak_threshold,
        moderate_threshold
    ):
        """
        Classify a numerical score into:

        Weak
        Moderate
        Strong

        Args:
            score: Numerical evidence score.
            weak_threshold: Upper limit for Weak.
            moderate_threshold: Upper limit for Moderate.

        Returns:
            Strength classification as a string.
        """

        if score < weak_threshold:
            return "Weak"

        elif score < moderate_threshold:
            return "Moderate"

        return "Strong"