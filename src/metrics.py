"""
Evaluation metrics for face liveness detection.

This module implements standard metrics used in liveness detection:
- APCER (Attack Presentation Classification Error Rate)
- BPCER (Bona Fide Presentation Classification Error Rate)
- EER (Equal Error Rate)
"""

from typing import Tuple, List
import numpy as np


def calculate_apcer(
    spoof_scores: np.ndarray,
    threshold: float
) -> float:
    """
    Calculate Attack Presentation Classification Error Rate (APCER).
    
    APCER measures the proportion of spoof attacks incorrectly
    classified as bonafide (false acceptance rate for attacks).
    
    Formula: APCER = FP / (FP + TN)
    where FP = false positives (spoofs classified as bonafide)
          TN = true negatives (spoofs correctly classified)
    
    Args:
        spoof_scores: Array of liveness scores for spoof samples (higher = more liveness-like)
        threshold: Classification threshold (scores >= threshold are classified as bonafide)
    
    Returns:
        APCER value in range [0.0, 1.0] (lower is better)
    
    Example:
        >>> spoof_scores = np.array([0.2, 0.3, 0.4, 0.5, 0.6])
        >>> apcer = calculate_apcer(spoof_scores, threshold=0.5)
        >>> print(f"APCER: {apcer:.3f}")  # 0.4 (2 out of 5 spoofs misclassified)
    """
    if len(spoof_scores) == 0:
        return 0.0
    
    # Scores >= threshold are classified as bonafide (false positive for spoofs)
    false_positives = np.sum(spoof_scores >= threshold)
    total_spoofs = len(spoof_scores)
    
    apcer = false_positives / total_spoofs
    return float(apcer)


def calculate_bpcer(
    bonafide_scores: np.ndarray,
    threshold: float
) -> float:
    """
    Calculate Bona Fide Presentation Classification Error Rate (BPCER).
    
    BPCER measures the proportion of bonafide samples incorrectly
    classified as spoof (false rejection rate for bonafide).
    
    Formula: BPCER = FN / (FN + TP)
    where FN = false negatives (bonafide classified as spoof)
          TP = true positives (bonafide correctly classified)
    
    Args:
        bonafide_scores: Array of liveness scores for bonafide samples
        threshold: Classification threshold (scores >= threshold are classified as bonafide)
    
    Returns:
        BPCER value in range [0.0, 1.0] (lower is better)
    
    Example:
        >>> bonafide_scores = np.array([0.7, 0.8, 0.9, 0.4, 0.5])
        >>> bpcer = calculate_bpcer(bonafide_scores, threshold=0.5)
        >>> print(f"BPCER: {bpcer:.3f}")  # 0.2 (1 out of 5 bonafide misclassified)
    """
    if len(bonafide_scores) == 0:
        return 0.0
    
    # Scores < threshold are classified as spoof (false negative for bonafide)
    false_negatives = np.sum(bonafide_scores < threshold)
    total_bonafide = len(bonafide_scores)
    
    bpcer = false_negatives / total_bonafide
    return float(bpcer)


def calculate_eer(
    bonafide_scores: np.ndarray,
    spoof_scores: np.ndarray
) -> Tuple[float, float]:
    """
    Calculate Equal Error Rate (EER) and corresponding threshold.
    
    EER is the error rate when APCER = BPCER.
    This is a common metric for biometric systems.
    
    Args:
        bonafide_scores: Array of liveness scores for bonafide samples
        spoof_scores: Array of liveness scores for spoof samples
    
    Returns:
        Tuple of (EER value, threshold) where EER is in [0.0, 1.0]
    
    Example:
        >>> bonafide = np.array([0.8, 0.9, 0.7, 0.85])
        >>> spoof = np.array([0.2, 0.3, 0.4, 0.5])
        >>> eer, threshold = calculate_eer(bonafide, spoof)
        >>> print(f"EER: {eer:.3f} at threshold {threshold:.3f}")
    """
    # TODO: Implement EER calculation
    # 1. Generate candidate thresholds (e.g., from min to max of all scores)
    # 2. For each threshold, calculate APCER and BPCER
    # 3. Find threshold where |APCER - BPCER| is minimized
    # 4. Return EER (average of APCER and BPCER at that threshold) and threshold
    
    all_scores = np.concatenate([bonafide_scores, spoof_scores])
    thresholds = np.linspace(all_scores.min(), all_scores.max(), 1000)
    
    min_diff = float('inf')
    eer_threshold = 0.5
    eer_value = 0.5
    
    for threshold in thresholds:
        apcer = calculate_apcer(spoof_scores, threshold)
        bpcer = calculate_bpcer(bonafide_scores, threshold)
        diff = abs(apcer - bpcer)
        
        if diff < min_diff:
            min_diff = diff
            eer_threshold = threshold
            eer_value = (apcer + bpcer) / 2.0
    
    return float(eer_value), float(eer_threshold)


if __name__ == "__main__":
    print("metrics module loaded")
    # Sanity check: metrics work
    bonafide = np.array([0.8, 0.9, 0.7, 0.85])
    spoof = np.array([0.2, 0.3, 0.4, 0.5])
    apcer = calculate_apcer(spoof, threshold=0.5)
    bpcer = calculate_bpcer(bonafide, threshold=0.5)
    assert 0.0 <= apcer <= 1.0 and 0.0 <= bpcer <= 1.0
    print(f"✓ Metrics work: APCER={apcer:.3f}, BPCER={bpcer:.3f}")

