from datetime import datetime, timedelta

from market.data_validator import DataValidator


validator = DataValidator()

print()
print("Required Field")
print("----------------")

print(
    validator.validate_required(
        25120,
        "Live Price",
    )
)

print(
    validator.validate_required(
        None,
        "Live Price",
    )
)

print()

print("Positive Value")
print("----------------")

print(
    validator.validate_positive(
        100,
        "Volume",
    )
)

print(
    validator.validate_positive(
        -5,
        "Volume",
    )
)

print()

print("Timestamp")
print("----------------")

print(
    validator.validate_timestamp(
        datetime.now(),
        10,
    )
)

print(
    validator.validate_timestamp(
        datetime.now() - timedelta(seconds=30),
        10,
    )
)