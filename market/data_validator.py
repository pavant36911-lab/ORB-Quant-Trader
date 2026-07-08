from datetime import datetime, timedelta


class ValidationResult:
    """
    Result of validating a single piece of market data.
    """

    def __init__(self, valid: bool, reason: str = ""):
        self.valid = valid
        self.reason = reason

    def __repr__(self):
        if self.valid:
            return "ValidationResult(valid=True)"
        return f"ValidationResult(valid=False, reason='{self.reason}')"


class DataValidator:
    """
    Validates structured market data before it is used
    to build a MarketSnapshot.
    """

    def validate_required(self, value, field_name):
        """
        Required fields cannot be None.
        """
        if value is None:
            return ValidationResult(False, f"{field_name} is missing")

        return ValidationResult(True)

    def validate_positive(self, value, field_name):
        """
        Values like price, volume and OI must be positive.
        """
        if value is None:
            return ValidationResult(False, f"{field_name} is missing")

        if value <= 0:
            return ValidationResult(False, f"{field_name} must be positive")

        return ValidationResult(True)

    def validate_timestamp(
        self,
        timestamp: datetime,
        max_age_seconds: int,
    ):
        """
        Detect stale data.
        """

        age = datetime.now() - timestamp

        if age > timedelta(seconds=max_age_seconds):
            return ValidationResult(False, "Data is stale")

        return ValidationResult(True)