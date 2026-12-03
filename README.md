# Calibrated Readmission Risk Models for Underserved Patient Populations

Code, model cards and calibration notebooks for the paper "Calibrated Readmission
Risk Models for Underserved Patient Populations".

## Release status

Status: Released (v1.0.0). Trained model weights, the calibration notebooks and
the cohort definition are public.

## Quick start

```bash
pip install -r requirements.txt
python src/calibrate.py --cohort data/cohort_2024.parquet --alpha 0.05
```
