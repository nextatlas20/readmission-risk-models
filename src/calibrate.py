"""Post-hoc calibration utilities (isotonic + group-wise recalibration)."""

import numpy as np
from sklearn.isotonic import IsotonicRegression


def fit_isotonic(scores: np.ndarray, labels: np.ndarray) -> IsotonicRegression:
    model = IsotonicRegression(out_of_bounds="clip")
    return model.fit(scores, labels)


def expected_calibration_error(scores: np.ndarray, labels: np.ndarray, bins: int = 10) -> float:
    edges = np.linspace(0.0, 1.0, bins + 1)
    error = 0.0
    for low, high in zip(edges[:-1], edges[1:]):
        mask = (scores >= low) & (scores < high)
        if mask.sum() == 0:
            continue
        gap = abs(labels[mask].mean() - scores[mask].mean())
        error += gap * mask.mean()
    return float(error)
