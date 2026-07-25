# Backtesting Module

## Overview

The Backtesting module validates the production Trading Decision Engine using historical market data.

Rather than implementing separate trading logic for historical analysis, the backtesting engine reuses the same production pipeline used during live trading. This ensures that strategies are evaluated under the exact same decision-making process that will be used in production.

---

# Goals

The primary goals of the Backtesting module are to:

- Validate trading strategies using historical data.
- Detect regressions in the Trading Decision Engine.
- Evaluate strategy performance before live deployment.
- Provide reproducible and auditable trading results.
- Generate performance metrics and reports.

---

# Design Principles

The Backtesting module follows these principles:

## 1. Single Source of Truth

All trading decisions must come from the production Trading Decision Engine.

No duplicate strategy logic should exist inside the backtesting package.

---

## 2. Production Pipeline Reuse

Backtesting executes the same pipeline used by live trading.

```
Historical Data
        ↓
CollectedData
        ↓
IndicatorManager
        ↓
MarketContextManager
        ↓
EvidenceManager
        ↓
DecisionManager
        ↓
StrategyManager
        ↓
RiskManager
        ↓
Execution Simulator
        ↓
Journal
        ↓
Report
```

---

## 3. Separation of Responsibilities

Each component has a single responsibility.

| Component | Responsibility |
|-----------|----------------|
| BacktestDataLoader | Load and validate historical market data |
| BacktestSessionRunner | Coordinate the complete backtest session |
| ExecutionSimulator | Simulate trade execution |
| BacktestJournal | Record executed trades |
| BacktestReport | Calculate performance statistics |
| Exporters | Export reports to external formats |

---

## 4. Deterministic Execution

Running the same historical dataset multiple times should always produce identical results.

---

## 5. No Look-Ahead Bias

Trading decisions must only use information available up to the current candle.

Future candles must never influence current decisions.

---

## 6. Auditability

Every executed trade must be traceable.

The BacktestJournal acts as the complete audit log of the backtest.

---

# Module Structure

```
backtesting/
│
├── backtest_data_loader.py
├── backtest_session_runner.py
├── execution_simulator.py
├── backtest_journal.py
├── backtest_report.py
├── exceptions.py
├── models/
└── exporters/
```

---

# Component Responsibilities

## BacktestDataLoader

Responsible for:

- Reading historical datasets
- Validating dataset integrity
- Filtering by date
- Returning immutable HistoricalCandles objects

Not responsible for:

- Indicators
- Trading decisions
- Reports
- Strategy logic

---

## BacktestSessionRunner

Responsible for coordinating the complete backtest execution.

It connects:

- Data Loader
- Trading Decision Engine
- Execution Simulator
- Journal
- Report

---

## ExecutionSimulator

Responsible for virtual order execution.

Examples:

- Entry execution
- Exit execution
- Stop Loss
- Target
- Position lifecycle

Future enhancements may include:

- Slippage
- Brokerage
- Partial fills
- Latency simulation

---

## BacktestJournal

Stores every executed trade.

Examples:

- Entry
- Exit
- Quantity
- PnL
- Exit Reason
- Risk
- Strategy metadata

The journal is the authoritative record of the backtest.

---

## BacktestReport

Calculates performance statistics from the journal.

Examples:

- Total Trades
- Win Rate
- Net Profit
- Profit Factor
- Maximum Drawdown
- Expectancy
- Average Risk-Reward

The report never executes trades.

---

## Exporters

Responsible only for exporting reports.

Examples:

- HTML
- CSV
- JSON
- PDF (future)
- Excel (future)

Exporters never calculate statistics.

---

# Future Roadmap

Potential enhancements include:

- Multi-instrument backtesting
- Portfolio backtesting
- Walk-forward analysis
- Monte Carlo simulations
- Strategy comparison
- Parameter optimization
- Brokerage simulation
- Slippage models
- Tick-level execution
- Parallel execution

---

# Testing Strategy

The Backtesting module is covered by unit and integration tests located under:

```
tests/backtesting/
```

Historical datasets used for testing are stored under:

```
fixtures/backtesting/
```

---

# Guiding Philosophy

The Backtesting module exists to answer one question:

> "If this Trading Decision Engine had been running during historical market conditions, how would it have performed?"

The answer should always be produced by the same production logic that will be used during live trading.