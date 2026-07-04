# QDE Architecture
Version: 1.0

---

# Vision

QDE (Quant Decision Engine) is an AI-powered Market Intelligence Platform.

Its purpose is NOT to generate Buy/Sell signals based on a few technical indicators.

Its purpose is to understand the market by collecting evidence from multiple data sources, generating market intelligence, and enabling a Decision Engine to make high-quality trading decisions.

---

# Core Philosophy

> QDE does not trade based on indicators.

> QDE trades based on evidence.

Indicators are only one source of evidence.

Every module contributes facts.

The Decision Engine reasons using those facts.

---

# High-Level Architecture

                    DATA SOURCES
-------------------------------------------------

Historical Data

Live Market Data

Option Chain

Global Markets

India VIX

Economic Calendar

News

FII / DII Data

Corporate Actions

-------------------------------------------------
                        │
                        ▼

                EVIDENCE PROVIDERS
-------------------------------------------------

EMA

VWAP

RSI

MACD

ADX

Volume Analysis

PCR

OI Analysis

Market Breadth

News Sentiment

-------------------------------------------------
                        │
                        ▼

              MARKET INTELLIGENCE
-------------------------------------------------

Trend

Momentum

Volatility

Institutional Bias

Options Bias

Global Bias

Market Regime

Opening Bias

Risk Environment

-------------------------------------------------
                        │
                        ▼

               DECISION ENGINE
-------------------------------------------------

Trade / No Trade

Long / Short

Confidence Score

Risk Score

Position Size

Stop Loss

Target

-------------------------------------------------
                        │
                        ▼

      BACKTESTING / PAPER / LIVE EXECUTION

---

# Layer Responsibilities

## Data Sources

Collect market information.

Never interpret data.

Examples:

Historical Candles

Option Chain

FII Data

News

Global Markets

---

## Evidence Providers

Convert raw market data into meaningful evidence.

Examples:

EMA

VWAP

RSI

MACD

ADX

PCR

Volume Analysis

Every Evidence Provider answers ONE question.

---

## Market Intelligence

Combines evidence into market understanding.

Examples:

Is market trending?

Is momentum increasing?

Are institutions buying?

Is volatility increasing?

What is today's market regime?

This layer DOES NOT generate trades.

---

## Decision Engine

Uses Market Intelligence.

Determines:

Trade or No Trade

Long or Short

Confidence

Risk

Position Size

This is the ONLY layer allowed to make trading decisions.

---

# Evidence Provider Standard

Every Evidence Provider returns the same structure.

```python
{
    "name": "...",

    "direction": "...",

    "strength": "...",

    "values": {
        ...
    }
}