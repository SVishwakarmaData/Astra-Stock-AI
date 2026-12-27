# Astra Stock AI — System Architecture

## 1. Overview

Astra is organized into separate components for data, prediction,
paper trading, portfolio analysis, computing and reporting.

## 2. Component structure

### Project index
Contains the project index and general overview material.

### Models and configuration
Contains the frozen prediction model and its configuration.

The corrected model is identified as `logreg_C_10.0`.

### Live paper trading
Contains the latest saved prediction and the official live
paper-trading ledger.

### Historical paper trading
Contains historical trading summaries and ledger records.

### Portfolio analysis
Contains portfolio equity, completed-trade and summary outputs.

### Intelligent Compute Engine
Contains the V25 engine, configuration, benchmarks, documentation
and validation reports.

### Market data
Contains the cleaned RELIANCE market-data file.

### Reports and dashboards
Contains performance and compute-related reporting outputs.

### Integration and validation
Contains the unified ledger and Phase 8 validation reports.

### Final documentation and release
Contains the project README, technical documentation and release
checklist.

## 3. Conceptual workflow

1. Market data is collected and prepared.
2. Features are calculated from available market observations.
3. The frozen model generates a prediction.
4. A paper-trading decision is recorded.
5. The hypothetical trade is evaluated when future market data
   becomes available.
6. Portfolio outputs summarize recorded results.
7. Reports and validation checks assess the system.

V25 separately evaluates computational workloads and resource
selection. It is not the stock prediction model.

## 4. Model workflow

The documented strategy is:

- Signal: close at session t.
- Entry: hypothetical close at session t+1.
- Exit: hypothetical close at session t+2.

The model uses six configured features and Logistic Regression.

## 5. Data protection

The following are protected components:
- Frozen prediction model.
- Official paper-trading ledger.
- Historical trading records.

Integration reporting must not silently overwrite or fabricate
trading records.

The unified ledger is a separate reporting dataset, not a replacement
for the official live ledger.

## 6. Current integration limitations

The live and historical ledgers have different schemas. Their fields
must be explicitly mapped before combined analysis.

The Phase 8 unified dataset contains 17 records:
- 16 live records.
- 1 historical record.

The latest saved prediction is older than the latest live ledger
signal. Integration readiness therefore does not establish
operational readiness.
