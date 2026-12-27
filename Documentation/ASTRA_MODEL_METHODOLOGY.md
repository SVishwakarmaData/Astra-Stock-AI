# Astra Stock AI — Model Methodology

## 1. Model identity

| Property | Value |
|---|---|
| Ticker | RELIANCE.NS |
| Algorithm | Logistic Regression |
| Model name | logreg_C_10.0 |
| Regularization parameter | C = 10.0 |
| Training rows | 1,005 |
| Training end date | 2026-02-16 |
| Cost per side | 0.002 |

The corrected configuration is stored in:

`01_Models_and_Configuration/Model_Configurations/astra_model_config_corrected.json`

## 2. Features

The model configuration specifies:

1. `return_1d`
2. `return_2d`
3. `return_5d`
4. `volatility_5d`
5. `distance_ma20`
6. `distance_ma50`

These features represent short-term returns, recent volatility and
price distance from moving averages.

## 3. Prediction strategy

The documented evaluation structure is:

- Signal generated using information available at close t.
- Hypothetical entry at close t+1.
- Hypothetical exit at close t+2.

This is a paper-trading methodology, not evidence of executable
real-world trading performance.

## 4. Model preservation

The corrected frozen model is:

`01_Models_and_Configuration/Frozen_Models/astra_frozen_model_corrected.joblib`

Recorded SHA256 fingerprint:

`a89641a41f397690c003da6f51210586eecd1324719ae7b552dadebaef6821a7`

The fingerprint should be checked whenever model integrity is
verified.

## 5. Interpretation and limitations

The configuration establishes the model type, features and training
scope. It does not establish future accuracy.

Do not infer profitability from model configuration alone.

Any performance statement must be supported by actual evaluation
records, appropriate costs and a clearly defined evaluation period.

The model should not be retrained or replaced as part of ordinary
reporting or ledger reconciliation without a separately documented
model-development task.
