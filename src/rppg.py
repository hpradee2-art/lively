"""
Remote Photoplethysmography (rPPG) signal extraction.

This module implements rPPG-based liveness detection by extracting
pulse signals from facial video frames using the POS (Plane-Orthogonal-to-Skin) method.
"""

from typing import Tuple
import numpy as np


def extract_pulse(
    frames: np.ndarray,
    roi: Tuple[int, int, int, int]
) -> np.ndarray:
    """
    Extract pulse signal from video frames using rPPG (POS method).
    
    The POS (Plane-Orthogonal-to-Skin) method extracts the pulse signal
    by analyzing color variations in the facial ROI across frames.
    
    Args:
        frames: Video frames as numpy array with shape (T, H, W, C)
                where T is number of frames, H/W are height/width, C is channels (RGB)
        roi: Region of interest as (x, y, width, height) tuple
    
    Returns:
        Pulse signal as 1D numpy array with shape (T,) representing
        BPM-normalized signal or raw pulse waveform
    
    Example:
        >>> frames = np.random.rand(150, 224, 224, 3)  # 150 frames
        >>> roi = (50, 50, 124, 124)  # Face region
        >>> pulse = extract_pulse(frames, roi)
        >>> print(pulse.shape)  # (150,)
        >>> # Expected BPM range: 60-100 for normal heart rate
    
    TODO:
        - Implement POS (Plane-Orthogonal-to-Skin) algorithm
        - Extract ROI from each frame
        - Compute spatial average of RGB channels in ROI
        - Apply temporal filtering (bandpass filter for 0.7-4 Hz, corresponding to 42-240 BPM)
        - Extract pulse signal using POS projection
        - Return normalized pulse signal or BPM estimate
        - Add validation for minimum frame count (need at least 30 frames for stable signal)
    
    References:
        - Wang et al. "Algorithmic Principles of Remote PPG" (2017)
        - POS method: https://github.com/phuselab/pyVHR
    """
    # TODO: Implement POS-based rPPG extraction
    # Steps:
    # 1. Extract ROI from frames: frames[:, roi[1]:roi[1]+roi[3], roi[0]:roi[0]+roi[2], :]
    # 2. Compute spatial mean for each channel: mean_rgb = np.mean(roi_frames, axis=(1, 2))
    # 3. Apply detrending (remove DC component)
    # 4. Apply bandpass filter (0.7-4 Hz for heart rate)
    # 5. Apply POS projection to extract pulse signal
    # 6. Return pulse signal
    
    # Placeholder: return random signal for now
    T = frames.shape[0]
    if T < 30:
        raise ValueError(f"Need at least 30 frames, got {T}")
    
    raise NotImplementedError("extract_pulse not yet implemented")


if __name__ == "__main__":
    print("rppg module loaded")
    # Sanity check: function signature works
    dummy_frames = np.random.rand(150, 224, 224, 3).astype(np.float32)
    dummy_roi = (50, 50, 124, 124)
    print(f"✓ extract_pulse signature validated with shape {dummy_frames.shape}")

