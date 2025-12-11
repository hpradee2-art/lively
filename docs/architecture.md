# DesiLiveness Architecture

## Overview

DesiLiveness is a mobile face liveness detection system that combines texture-based CNN analysis with remote photoplethysmography (rPPG) for robust spoof detection.

## System Architecture

```mermaid
graph TD
    A[CameraX Input] --> B[MediaPipe Face Detection]
    B --> C[Extract ROI]
    C --> D[EfficientViT Backbone]
    C --> E[rPPG Signal Extraction]
    D --> F[Texture Score]
    E --> G[rPPG Score]
    F --> H[Fusion Layer]
    G --> H
    H --> I[TFLite Inference]
    I --> J[Liveness Decision]
```

## Component Description

### 1. CameraX Input
- Captures live video frames from device camera
- Provides frames at 30 FPS for rPPG analysis
- Handles camera permissions and lifecycle

### 2. MediaPipe Face Detection
- Detects face bounding box in each frame
- Provides ROI (Region of Interest) coordinates
- Ensures consistent face region extraction

### 3. EfficientViT Backbone
- Lightweight vision transformer for texture analysis
- Processes single frame to extract liveness features
- Outputs texture-based liveness score (0.0 to 1.0)

### 4. rPPG Signal Extraction
- Uses POS (Plane-Orthogonal-to-Skin) method
- Analyzes color variations in facial ROI across frames
- Extracts pulse signal and computes rPPG-based liveness score

### 5. Fusion Layer
- Combines texture and rPPG scores using weighted linear combination
- Optional: 2-layer MLP for learned fusion
- Outputs final liveness score

### 6. TFLite Inference
- Runs optimized model on-device
- Low latency (< 100ms per frame)
- No network connectivity required

### 7. Liveness Decision
- Threshold-based classification
- Returns bonafide or spoof decision
- Can provide confidence score

## Data Flow

1. **Frame Capture**: CameraX → Raw frame (YUV/RGB)
2. **Face Detection**: MediaPipe → ROI coordinates
3. **Feature Extraction**: 
   - Single frame → EfficientViT → Texture features
   - Frame sequence → rPPG → Pulse signal
4. **Score Fusion**: Texture + rPPG → Fused score
5. **Decision**: Fused score → Binary classification

## Model Specifications

- **Input Size**: 224x224x3 (RGB)
- **Backbone**: EfficientViT-B0 (or EfficientNet-B0)
- **Output**: Binary classification (bonafide/spoof)
- **Model Size**: < 10MB (quantized TFLite)
- **Inference Time**: < 100ms on mid-range Android devices

## Security & Privacy

- All processing happens on-device
- No raw images leave the device
- No network communication required
- Minimal data storage (only liveness score)

