# ASTRA — PHASE 8 FINAL VALIDATION

Generated: 2026-12-27T11:15:00.621079+00:00

## Status

- Integration: READY_WITH_WARNINGS
- Operational readiness: NOT_READY

## Validation counts

- Passed: 24
- Warnings: 1
- Failed: 0

## Trading data

- Live records: 16
- Historical records: 1
- Unified records: 17
- Duplicate records: 0

## Prediction freshness

- Prediction date: 2026-11-12 00:00:00
- Latest live signal: 2026-12-22 00:00:00
- Latest market data: 2026-12-24 00:00:00+05:30
- Fresh: False

## Model

- Model: logreg_C_10.0
- C: 10.0
- Frozen model SHA256: a89641a41f397690c003da6f51210586eecd1324719ae7b552dadebaef6821a7

## V25

- Release confirmation: READY

## Safety

Original live ledger, historical ledger, frozen model, prediction and
market data were not modified.

## Check details

| Check | Status | Detail |
|---|---|---|
| file_live_ledger | PASS | astra_live_paper_trading_ledger.csv |
| file_historical_ledger | PASS | astra_paper_trading_ledger_C10_clean.csv |
| file_unified_ledger | PASS | ASTRA_C10_UNIFIED_LEDGER_V1.csv |
| file_prediction | PASS | astra_latest_prediction_C10.json |
| file_corrected_config | PASS | astra_model_config_corrected.json |
| file_frozen_model | PASS | astra_frozen_model_corrected.joblib |
| file_market_data | PASS | astra_reliance_raw_data_clean.csv |
| file_v25_module | PASS | astra_intelligent_compute_v25.py |
| file_v25_config | PASS | astra_intelligent_compute_v25_config.json |
| file_v25_release | PASS | astra_v25_corrected_release_confirmation.json |
| live_ledger_integrity | PASS | 16 records |
| historical_ledger_integrity | PASS | 1 records |
| unified_row_preservation | PASS | 17 unified rows |
| unified_source_labels | PASS | Source labels present |
| unified_source_coverage | PASS | {'LIVE_LEDGER': 16, 'HISTORICAL_LEDGER': 1} |
| unified_duplicate_check | PASS | 0 duplicate records |
| corrected_model_C10 | PASS | C=10.0 |
| frozen_model_integrity | PASS | SHA256: a89641a41f397690c003da6f51210586eecd1324719ae7b552dadebaef6821a7 |
| prediction_model_identity | PASS | logreg_C_10.0 |
| prediction_ticker | PASS | RELIANCE.NS |
| prediction_freshness | WARNING | Prediction=2026-11-12 00:00:00; latest live signal=2026-12-22 00:00:00 |
| market_data_date_coverage | PASS | 1264 rows; latest date=2026-12-24 00:00:00+05:30 |
| v25_python_syntax | PASS | Module parses successfully |
| v25_release_confirmation | PASS | Release report contains READY |
| initial_integration_report | PASS | Report readable |