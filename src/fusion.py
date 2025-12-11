"""
Multi-modal score fusion for liveness detection.

This module combines texture-based (CNN) and rPPG-based scores
using a learned or rule-based fusion strategy.
"""

from typing import Optional
import numpy as np

from src.config import FUSION_WEIGHT_TEXTURE, FUSION_WEIGHT_RPPG


def fuse(
    texture_score: float,
    rppg_score: float,
    weight_texture: Optional[float] = None,
    weight_rppg: Optional[float] = None
) -> float:
    """
    Fuse texture-based and rPPG-based liveness scores.
    
    Uses a weighted linear combination of the two scores.
    Higher scores indicate higher liveness probability.
    
    Args:
        texture_score: Liveness score from texture/CNN model (0.0 to 1.0)
        rppg_score: Liveness score from rPPG analysis (0.0 to 1.0)
        weight_texture: Weight for texture score (default from config)
        weight_rppg: Weight for rPPG score (default from config)
    
    Returns:
        Fused liveness score in range [0.0, 1.0]
    
    Example:
        >>> texture = 0.8  # High texture-based confidence
        >>> rppg = 0.6     # Moderate rPPG confidence
        >>> fused = fuse(texture, rppg)
        >>> print(fused)  # Weighted combination, e.g., 0.72
    
    TODO:
        - Implement weighted linear fusion (current stub)
        - Add learned fusion using 2-layer MLP (optional enhancement)
        - Add score normalization if needed
        - Validate input score ranges [0, 1]
        - Add alternative fusion methods (product, max, etc.)
    """
    weight_t = weight_texture if weight_texture is not None else FUSION_WEIGHT_TEXTURE
    weight_r = weight_rppg if weight_rppg is not None else FUSION_WEIGHT_RPPG
    
    # Validate inputs
    if not (0.0 <= texture_score <= 1.0):
        raise ValueError(f"texture_score must be in [0, 1], got {texture_score}")
    if not (0.0 <= rppg_score <= 1.0):
        raise ValueError(f"rppg_score must be in [0, 1], got {rppg_score}")
    
    # TODO: Implement simple weighted fusion
    # fused_score = weight_t * texture_score + weight_r * rppg_score
    
    # TODO (optional): Implement learned 2-layer MLP fusion
    # import tensorflow as tf
    # inputs = tf.concat([texture_score, rppg_score], axis=-1)
    # x = tf.keras.layers.Dense(64, activation='relu')(inputs)
    # x = tf.keras.layers.Dropout(0.2)(x)
    # fused_score = tf.keras.layers.Dense(1, activation='sigmoid')(x)
    
    # Placeholder implementation
    fused_score = weight_t * texture_score + weight_r * rppg_score
    return float(np.clip(fused_score, 0.0, 1.0))


if __name__ == "__main__":
    print("fusion module loaded")
    # Sanity check: fusion works
    score = fuse(0.8, 0.6)
    assert 0.0 <= score <= 1.0, "Fused score must be in [0, 1]"
    print(f"✓ Fusion works: texture=0.8, rppg=0.6 -> fused={score:.3f}")

