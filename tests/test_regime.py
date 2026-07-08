from market_context.regime import (
    TrendRegime,
    VolatilityRegime,
    EventRegime,
    RegimeContext,
)


context = RegimeContext(
    trend=TrendRegime.TRENDING,
    volatility=VolatilityRegime.HIGH,
    event=EventRegime.EXPIRY,
)

print()

print("Trend")
print("---------")
print("Trending :", context.is_trending())
print("Ranging  :", context.is_ranging())

print()

print("Volatility")
print("---------")
print("Normal    :", context.is_normal_volatility())
print("High      :", context.is_high_volatility())
print("Extreme   :", context.is_extreme_volatility())

print()

print("Events")
print("---------")
print("Expiry    :", context.is_expiry_day())
print("Macro     :", context.is_macro_event())

print()

print(context)