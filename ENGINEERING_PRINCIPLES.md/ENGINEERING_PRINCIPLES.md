--------------------------------------------------
Evidence Provider Principles (Frozen v1.0)
--------------------------------------------------

Rule 1
An Evidence Provider measures only its own indicator.

Rule 2
An Evidence Provider is a pure function.

Given the same input, it must always produce
the same output.

Rule 3
An Evidence Provider never mutates its input.

Input candle data is read-only.

Rule 4
An Evidence Provider may use shared mathematical
calculation utilities.

Example:

calculate_atr()
calculate_ema()
calculate_macd()

However, it must never consume another
Evidence Provider's interpreted output.

Rule 5
Strength and Confidence are different concepts.

Strength measures evidence.

Confidence measures trust in that evidence.

Confidence belongs to future versions of QDE.

Rule 6
Evidence Providers never communicate
with each other.

Evidence fusion belongs exclusively
to the Decision Engine.