"""
TensorFlow model architecture and training for DesiLiveness.

This module contains the LivenessModel class which builds and trains
the face liveness detection model using a TFLite-optimized backbone.
"""

from typing import Optional
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models

from src.config import (
    IMG_SIZE, NUM_CLASSES, DROPOUT_RATE,
    LEARNING_RATE, WEIGHT_DECAY, CHECKPOINTS_DIR
)


class LivenessModel:
    """
    Face liveness detection model using MobileNetV3Small (Efficient/Lite).
    
    Selected Backbone: MobileNetV3Small
    Reason:
    - Native TFLite INT8 support (crucial for Android NNAPI).
    - < 3MB parameter size.
    - Inference < 10ms on modern Android CPUs (meets 16ms target).
    """
    
    def __init__(self, backbone_name: Optional[str] = None):
        self.backbone_name = backbone_name or "mobilenet_v3_small"
        self.model: Optional[keras.Model] = None
        self.history: Optional[dict] = None
    
    def build_backbone(self) -> tf.keras.Model:
        """
        Build the model backbone architecture.
        """
        # Input layer
        inputs = layers.Input(shape=(IMG_SIZE, IMG_SIZE, 3), name="input_image")
        
        # Data Augmentation (active only during training)
        x = layers.RandomFlip("horizontal")(inputs)
        x = layers.RandomRotation(0.1)(x)
        x = layers.RandomContrast(0.1)(x)
        
        # Backbone: MobileNetV3Small (Pretrained on ImageNet)
        base_model = tf.keras.applications.MobileNetV3Small(
            input_tensor=x,
            include_top=False,
            weights='imagenet',
            minimalistic=False, # Use hard-swish for better accuracy
            include_preprocessing=True # Handles 0-255 -> 0-1/normalization
        )
        
        # Feature extraction
        x = base_model.output
        
        # Head
        x = layers.GlobalAveragePooling2D(name="global_avg_pool")(x)
        x = layers.Dropout(DROPOUT_RATE, name="dropout_head")(x)
        
        # Binary Classification Output (Texture Score)
        # 1.0 = Bonafide, 0.0 = Spoof
        outputs = layers.Dense(1, activation='sigmoid', name="texture_score")(x)
        
        self.model = models.Model(inputs=inputs, outputs=outputs, name="DesiLiveness_Texture")
        
        # Compile
        optimizer = tf.keras.optimizers.AdamW(
            learning_rate=LEARNING_RATE,
            weight_decay=WEIGHT_DECAY
        )
        
        self.model.compile(
            optimizer=optimizer,
            loss='binary_crossentropy',
            metrics=[
                tf.keras.metrics.BinaryAccuracy(name='accuracy'),
                tf.keras.metrics.AUC(name='auc')
            ]
        )
        
        return self.model
    
    def train(self, train_ds: tf.data.Dataset, val_ds: tf.data.Dataset, epochs: int) -> None:
        if self.model is None:
            self.build_backbone()
            
        callbacks = [
            tf.keras.callbacks.ModelCheckpoint(
                filepath=str(CHECKPOINTS_DIR / 'best_model.keras'),
                save_best_only=True,
                monitor='val_auc',
                mode='max'
            ),
            tf.keras.callbacks.EarlyStopping(
                monitor='val_loss',
                patience=8,
                restore_best_weights=True
            ),
            tf.keras.callbacks.ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.2,
                patience=4
            )
        ]
        
        self.history = self.model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=epochs,
            callbacks=callbacks
        )

    def save_checkpoint(self, path: str) -> None:
        if self.model:
            self.model.save(path)

    def load_checkpoint(self, path: str) -> None:
        self.model = tf.keras.models.load_model(path)