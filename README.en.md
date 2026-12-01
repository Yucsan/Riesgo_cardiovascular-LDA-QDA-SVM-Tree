# 🫀 Cardiovascular risk: comparison of five classifiers

[Versión en español](README.md)

Logistic regression, LDA, QDA, SVC and decision tree for predicting heart-failure mortality in 299 patients. Stratified 80/20 split, 5-fold Stratified K-Fold and `GridSearchCV` for SVC.

## ⚠️ Later review: data leakage
`tension` (blood pressure) and `fumador` (smoker) fully determine `fallecimiento` (death) in this dataset. The notebook's original results **do not reflect real predictive ability**, so the models were re-evaluated without those columns, with the same seed and split:

| Model | Original test (with leakage) | CV without leakage | Test without leakage | Death recall without leakage |
|---|---|---|---|---|
| Logistic regression | 91.7% | 80.7% | 83.3% | 0.58 |
| LDA | 88.3% | 80.7% | 81.7% | 0.58 |
| QDA | 86.7% | 73.6% | 73.3% | 0.32 |
| SVC | 91.7% | 79.9% | 81.7% | 0.58 |
| **Decision tree** | 95.0% | **83.7%** | **83.3%** | **0.74** |

The tree is still the best in cross-validation, but at around **83%**, not 95%. When `seguimiento` (follow-up time), which may not be known when predicting, is also removed, its test accuracy falls to **68.3%**, the same as always predicting the majority class.

The re-evaluation was done in a separate script; the notebook keeps the original analysis. The tree in the image is also the original:

![Decision tree](images/arbol.png)

## What I learned
- A very high metric is a reason to review the data before celebrating.
- Accuracy is not enough with imbalanced classes: here, the recall of deaths matters.
- The model should be chosen with cross-validation. The original notebook chooses it with the test set.

## How to run it
Open `Chang_Cam_FernandoYucsan_ECV.ipynb` next to `historial_clinico.csv`. To reproduce the re-evaluation: `python reevaluacion_sin_fuga.py`. Requires pandas, scikit-learn and Matplotlib.

> With scikit-learn 1.9, the wildcard import `from sklearn.model_selection import *` fails. Replace it with `from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold, GridSearchCV`. The figures above were reproduced this way.

Educational project, **not a clinical tool**.
