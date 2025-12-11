"""
Configuration constants for DesiLiveness.

Centralizes all hyperparameters, paths, and model settings.
"""

import os
from pathlib import Path

# Image preprocessing
IMG_SIZE = 224  # Input image size (height, width)
IMG_CHANNELS = 3  # RGB channels

# Training hyperparameters
BATCH_SIZE = 32
EPOCHS = 100
LEARNING_RATE = 1e-4
WEIGHT_DECAY = 1e-5

# Model architecture
BACKBONE = "efficientnet-b0"  # TODO: Can be swapped to EfficientViT or other backbones
NUM_CLASSES = 2  # bonafide vs spoof
DROPOUT_RATE = 0.3

# Dataset paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
BONAFIDE_DIR = RAW_DATA_DIR / "bonafide"
SPOOF_DIR = RAW_DATA_DIR / "spoof"

# Model paths
MODELS_DIR = BASE_DIR / "models"
CHECKPOINTS_DIR = MODELS_DIR / "checkpoints"
TFLITE_DIR = MODELS_DIR / "tflite"
MODEL_PATH = CHECKPOINTS_DIR / "best_model.h5"
TFLITE_MODEL_PATH = TFLITE_DIR / "desi_liveness.tflite"

# rPPG settings
RPPG_FPS = 30  # Frames per second for video processing
RPPG_WINDOW_SIZE = 150  # Number of frames for rPPG extraction
ROI_DEFAULT = (0, 0, IMG_SIZE, IMG_SIZE)  # Default ROI (x, y, width, height)

# Fusion settings
FUSION_WEIGHT_TEXTURE = 0.6  # Weight for texture-based score
FUSION_WEIGHT_RPPG = 0.4  # Weight for rPPG-based score

# Evaluation thresholds
LIVENESS_THRESHOLD = 0.5  # Threshold for binary classification

# Reproducibility
SEED = 42

# Create directories if they don't exist
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, BONAFIDE_DIR, SPOOF_DIR,
                  MODELS_DIR, CHECKPOINTS_DIR, TFLITE_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    print(f"Config module loaded. Base directory: {BASE_DIR}")

