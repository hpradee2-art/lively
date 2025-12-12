"""
Multi-modal score fusion using a lightweight MLP.
"""

import tensorflow as tf
from tensorflow import keras
import numpy as np

def build_fusion_model():
    """
    Build a tiny MLP for fusing Texture and rPPG scores.
    Input: (2,) -> [texture_score, rppg_score]
    Output: (1,) -> Liveness Probability
    """
    inputs = keras.Input(shape=(2,), name="scores_input")
    x = keras.layers.Dense(8, activation='relu')(inputs)
    outputs = keras.layers.Dense(1, activation='sigmoid')(x)
    return keras.Model(inputs=inputs, outputs=outputs, name="FusionMLP")

class FusionEngine:
    def __init__(self, model_path=None):
        if model_path:
            self.model = keras.models.load_model(model_path)
        else:
            self.model = build_fusion_model()
    
    def predict(self, texture_score, rppg_score):
        X = np.array([[texture_score, rppg_score]], dtype=np.float32)
        return float(self.model(X, training=False)[0,0])

def fuse(texture_score: float, rppg_score: float) -> float:
    # Heuristic fallback if MLP is not loaded
    # Weighted average: Texture is usually more reliable (0.7) than rPPG (0.3)
    return 0.7 * texture_score + 0.3 * rppg_score

