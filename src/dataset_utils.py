"""
Dataset utilities for loading, preprocessing, and augmenting face images.

This module provides functions for:
- Creating folder structures
- Loading images from disk
- Applying data augmentation
"""

import os
from pathlib import Path
from typing import Tuple, Optional
import numpy as np
from PIL import Image

from src.config import BONAFIDE_DIR, SPOOF_DIR, PROCESSED_DATA_DIR


def create_folder_structure(base_dir: str) -> None:
    """
    Create the standard folder structure for datasets.
    
    Creates:
    - base_dir/raw/bonafide/
    - base_dir/raw/spoof/
    - base_dir/processed/
    
    Args:
        base_dir: Base directory path (e.g., 'data')
    
    Example:
        >>> create_folder_structure('data')
        >>> # Creates data/raw/bonafide/, data/raw/spoof/, data/processed/
    """
    base_path = Path(base_dir)
    folders = [
        base_path / "raw" / "bonafide",
        base_path / "raw" / "spoof",
        base_path / "processed"
    ]
    
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
    
    # TODO: Add logging to confirm folder creation
    # TODO: Add validation to check if folders were created successfully


def load_image(path: str) -> np.ndarray:
    """
    Load an image from disk and return as numpy array.
    
    Args:
        path: Path to the image file
    
    Returns:
        Image as numpy array with shape (H, W, C) and values in [0, 255]
        or normalized to [0, 1] based on implementation
    
    Raises:
        FileNotFoundError: If the image file doesn't exist
        ValueError: If the image cannot be decoded
    
    Example:
        >>> img = load_image('data/raw/bonafide/image001.jpg')
        >>> print(img.shape)  # (224, 224, 3)
    
    TODO:
        - Implement image loading using PIL or OpenCV
        - Add normalization option (normalize to [0, 1] or [-1, 1])
        - Add resizing to IMG_SIZE from config
        - Handle different image formats (JPEG, PNG, etc.)
        - Add error handling for corrupted images
    """
    # TODO: Implement image loading
    # img = Image.open(path)
    # img = img.convert('RGB')
    # img = img.resize((IMG_SIZE, IMG_SIZE))
    # img_array = np.array(img)
    # return img_array
    raise NotImplementedError("load_image not yet implemented")


def augment_image(img: np.ndarray) -> np.ndarray:
    """
    Apply data augmentation to an image.
    
    Augmentations may include:
    - Random horizontal flip
    - Random rotation
    - Random brightness/contrast adjustment
    - Random crop
    
    Args:
        img: Input image as numpy array with shape (H, W, C)
    
    Returns:
        Augmented image as numpy array with same shape
    
    Example:
        >>> img = load_image('data/raw/bonafide/image001.jpg')
        >>> aug_img = augment_image(img)
        >>> assert img.shape == aug_img.shape
    
    TODO:
        - Implement augmentation pipeline using TensorFlow/Keras or Albumentations
        - Add random horizontal flip (p=0.5)
        - Add random rotation (±15 degrees)
        - Add random brightness adjustment (±20%)
        - Add random contrast adjustment (±20%)
        - Add random crop with padding
        - Make augmentations configurable via config.py
    """
    # TODO: Implement augmentation
    # import tensorflow as tf
    # # Apply augmentations
    # return augmented_img
    raise NotImplementedError("augment_image not yet implemented")


if __name__ == "__main__":
    print("dataset_utils module loaded")
    # Sanity check: test folder creation
    test_dir = "test_data_structure"
    create_folder_structure(test_dir)
    assert Path(test_dir).exists(), "Folder structure creation failed"
    print("✓ Folder structure creation works")

