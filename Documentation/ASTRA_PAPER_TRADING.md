# Astra Stock AI — Paper Trading

## 1. Purpose

Paper trading records hypothetical prediction decisions and evaluates
them against later market observations.

It does not involve actual brokerage execution or real-money trades.

## 2. Strategy timing

The configured strategy uses:

- Signal at close t.
- Hypothetical entry at close t+1.
- Hypothetical exit at close t+2.

## 3. Main files

Official live ledger:

`02_Live_Paper_Trading/Live_Ledger/astra_live_paper_trading_ledger.csv`

Latest saved prediction:

`02_Live_Paper_Trading/Predictions/astra_latest_prediction_C10.json`

Historical C10 ledger:

`03_Historical_Paper_Trading/astra_paper_trading_ledger_C10_clean.csv`

Unified reporting dataset:

`08_Integration_and_Validation/ASTRA_C10_UNIFIED_LEDGER_V1.csv`

The unified dataset does not replace either source ledger.

## 4. Recorded integration snapshot

At Phase 8 validation:

- Live ledger: 16 records.
- Historical ledger: 1 record.
- Unified dataset: 17 records.
- Duplicate ticker/model/signal-date records: 0.

These figures describe the recorded snapshot and may change as
legitimate new records are added.

## 5. Evaluation

A paper trade should only be evaluated after the required future
market observations are available.

The evaluation process should preserve:
- Signal date.
- Signal close.
- Prediction and decision.
- Entry and exit dates.
- Entry and exit prices.
- Gross return.
- Estimated costs.
- Net return.
- Outcome status.

Do not create missing predictions retrospectively unless genuine
prediction evidence exists.

Do not fabricate missing entry prices, exit prices or outcomes.

## 6. Current outstanding issue

The latest saved prediction inspected during Phase 8 was dated
12 November 2026.

The latest live ledger signal was dated 22 December 2026.

The cleaned market-data file extended through 24 December 2026.

A fresh prediction workflow must be validated before operational use.

## 7. Important limitations

Paper-trading results are hypothetical. They do not account for every
real-world execution issue, including liquidity, slippage, market
impact and broker-specific costs.

A limited record count is not sufficient to establish a robust
long-term trading edge.
