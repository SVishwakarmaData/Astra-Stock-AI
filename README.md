# Astra Stock AI

An experimental stock-market analytics and machine-learning project
built around market data processing, prediction research, paper trading,
portfolio analysis and intelligent computing.

## Project overview

Astra Stock AI is a personal technical project exploring how financial
market data, machine learning and computational resource management can
be combined in one research workflow.

The project currently focuses on RELIANCE.NS.

It contains:
- Historical market data and feature engineering.
- A frozen Logistic Regression prediction model.
- Historical and live paper-trading records.
- Portfolio analysis outputs.
- An intelligent CPU/GPU Compute Engine (V25).
- Integration and validation reports.

**Project status:** IN PROGRESS.

**Important:** Astra is an experimental research and paper-trading
project. It is not a production trading system and does not provide
investment recommendations.

## Current model

| Property | Configuration |
|---|---|
| Ticker | RELIANCE.NS |
| Model | Logistic Regression |
| Model identifier | logreg_C_10.0 |
| Regularization C | 10.0 |
| Training rows | 1,005 |
| Training end date | 16 February 2026 |
| Features | 6 |
| Cost per side | 0.002 |

### Model features

- return_1d
- return_2d
- return_5d
- volatility_5d
- distance_ma20
- distance_ma50

The documented strategy uses the signal at close t, hypothetical
entry at close t+1 and hypothetical exit at close t+2.

No claim of guaranteed prediction accuracy or profitability is made.

## Project architecture

| Directory | Purpose |
|---|---|
| 00_Project_Index | Project index and overview |
| 01_Models_and_Configuration | Frozen models and configurations |
| 02_Live_Paper_Trading | Live predictions and trading ledger |
| 03_Historical_Paper_Trading | Historical trading records |
| 04_Portfolio_Analysis | Portfolio outputs |
| 05_Intelligent_Compute_Engine | V25 compute engine |
| 06_Market_Data | Processed market data |
| 07_Reports_and_Dashboards | Reports and dashboard outputs |
| 08_Integration_and_Validation | Integration reports |
| 09_Final_Documentation_and_Release | Final project documentation |

## Intelligent Compute Engine V25

V25 assesses computational workloads and selects CPU or GPU resources
using benchmark evidence and runtime safety checks.

Its verified release includes CPU/GPU assessment, benchmark-aware
selection, memory safety checks, CPU fallback and a high-transfer-risk
CPU preference.

The currently documented benchmark is a 3000 x 3000 matrix
multiplication on x86_64 CPU and NVIDIA Tesla T4 GPU. The observed
speedup was approximately 37.95x in that tested environment only.

This is not a guarantee of performance on other systems.

## Current validation status

Phase 7: V25 release validation — READY.

Phase 8: Integration and final validation — COMPLETED WITH WARNING.

The final integration validation recorded:
- 24 checks passed.
- 1 warning.
- 0 failures.

The latest saved prediction is dated 12 November 2026, while the latest
live ledger signal is dated 22 December 2026. Market data was available
through 24 December 2026 at the time of validation.

Therefore, operational readiness is NOT READY.

## Important limitations

- The latest saved prediction is outdated.
- Paper-trading history is limited.
- Missing historical signal records must not be fabricated.
- The available V25 benchmark evidence covers one tested workload.
- Portfolio outputs should not be interpreted as proof of live-market
  profitability.
- Further operational validation is required.

## Documentation

See the `09_Final_Documentation_and_Release` directory for:
- Architecture
- Model methodology
- Paper-trading methodology
- Setup guide
- Release checklist

## Disclaimer

This project is for educational, research and portfolio demonstration
purposes. It is not financial advice, a broker, or an automated
real-money trading service.
