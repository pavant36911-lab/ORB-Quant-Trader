from market_context.market_bias import (
    PCRBias,
    InstitutionalBias,
    GlobalBias,
    MarketBiasContext,
)

context = MarketBiasContext(
    pcr=PCRBias.STRONG_BULL,
    institutional=InstitutionalBias.BULLISH,
    global_bias=GlobalBias.NEUTRAL,
)

print()

print("PCR Bias")
print("----------------")
print("Bullish :", context.is_pcr_bullish())
print("Bearish :", context.is_pcr_bearish())
print("Neutral :", context.is_pcr_neutral())

print()

print("Institutional Bias")
print("----------------")
print("Bullish :", context.is_institutional_bullish())
print("Bearish :", context.is_institutional_bearish())
print("Neutral :", context.is_institutional_neutral())

print()

print("Global Bias")
print("----------------")
print("Bullish :", context.is_global_bullish())
print("Bearish :", context.is_global_bearish())
print("Neutral :", context.is_global_neutral())

print()
print(context)