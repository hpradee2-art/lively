"""
Dataset utilities for loading, preprocessing, and augmenting face images.
"""

import os
from pathlib import Path
from typing import Tuple, Optional
import tensorflow as tf
from src.config import IMG_SIZE

def create_folder_structure(base_dir: str) -> None:
    """Create the standard folder structure for datasets."""
    base_path = Path(base_dir)
    for folder in [base_path / "raw" / "bonafide", base_path / "raw" / "spoof", base_path / "processed"]:
        folder.mkdir(parents=True, exist_ok=True)

def load_image(path: str) -> tf.Tensor:
    """
    Load and preprocess an image file using TensorFlow ops.
    Returns: Float32 Tensor (224, 224, 3) normalized to [0, 255] for MobileNetV3.
    """
    img_raw = tf.io.read_file(path)
    img = tf.io.decode_image(img_raw, channels=3, expand_animations=False)
    img = tf.image.resize(img, [IMG_SIZE, IMG_SIZE])
    # MobileNetV3 with include_preprocessing=True expects [0, 255] pixels
    # We just ensure it's float32
    return tf.cast(img, tf.float32)

def augment_image(img: tf.Tensor) -> tf.Tensor:
    """
    Apply random data augmentation for training robustness.
    """
    img = tf.image.random_flip_left_right(img)
    img = tf.image.random_brightness(img, max_delta=0.1)
    img = tf.image.random_contrast(img, lower=0.9, upper=1.1)
    img = tf.image.random_saturation(img, lower=0.9, upper=1.1)
    # Random 90-degree rotations can be harmful for face detection contexts, 
    # but small rotations are handled by the model.py layer.
    return img

def build_dataset(data_dir: Path, batch_size: int = 32, is_training: bool = True):
    """
    Create a tf.data.Dataset from directory structure.
    Expects: data_dir/bonafide and data_dir/spoof
    """
    # Use image_dataset_from_directory for efficient directory walking
    ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        labels='inferred',
        label_mode='binary', # 0=bonafide, 1=spoof (check class_names order!)
        class_names=['spoof', 'bonafide'], # Force order: 0=spoof, 1=bonafide
        color_mode='rgb',
        batch_size=batch_size,
        image_size=(IMG_SIZE, IMG_SIZE),
        shuffle=is_training,
        seed=42
    )

    if is_training:
        ds = ds.map(lambda x, y: (augment_image(x), y), num_parallel_calls=tf.data.AUTOTUNE)
    
    return ds.prefetch(tf.data.AUTOTUNE)