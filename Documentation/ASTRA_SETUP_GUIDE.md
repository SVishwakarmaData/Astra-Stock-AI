# Astra Stock AI — Setup and Reproduction Guide

## 1. Environment

The project has been developed using a Google Colab and Google Drive
workflow.

The project root used during development is:

`/content/drive/MyDrive/Astra_Stock_AI`

## 2. Accessing project files

1. Open Google Colab.
2. Mount Google Drive.
3. Set the project root to the path above.
4. Confirm that the project folders are accessible.
5. Inspect the relevant configuration and input files before running
   any workflow.

Example:

```python
from google.colab import drive
drive.mount("/content/drive")

from pathlib import Path
ROOT = Path("/content/drive/MyDrive/Astra_Stock_AI")

assert ROOT.exists()
print("Astra project directory is accessible.")
```

## 3. Important files

Corrected model configuration:

`01_Models_and_Configuration/Model_Configurations/astra_model_config_corrected.json`

Frozen model:

`01_Models_and_Configuration/Frozen_Models/astra_frozen_model_corrected.joblib`

Cleaned market data:

`06_Market_Data/astra_reliance_raw_data_clean.csv`

V25 engine:

`05_Intelligent_Compute_Engine/Engine/astra_intelligent_compute_v25.py`

## 4. Dependencies

The exact environment should be recovered from the original notebooks
or execution environment before attempting a complete reproduction.

Likely components include Python, pandas, NumPy and scikit-learn.
Additional dependencies may be required by individual modules.

Do not assume that installing a generic package list is sufficient
to reproduce every historical result.

## 5. Safe reproduction procedure

1. Mount the project directory.
2. Inspect the configuration.
3. Confirm input data availability.
4. Confirm model file identity.
5. Use copies or separate output paths for experiments.
6. Run validation before recording results.
7. Preserve the official ledger and frozen model.

## 6. Reproduction limitations

This guide documents the project layout and access procedure.
A complete clean-environment reproduction has not been certified
by this documentation task.

No real-money trading execution is supported or implied.
