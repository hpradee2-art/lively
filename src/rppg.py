"""
Remote Photoplethysmography (rPPG) signal extraction using POS algorithm.
"""

from typing import Tuple, Optional
import numpy as np
import scipy.signal

def extract_pulse(
    frames: np.ndarray,
    roi: Optional[Tuple[int, int, int, int]] = None
) -> float:
    """
    Extract pulse score/signal using Plane-Orthogonal-to-Skin (POS) method.
    
    Args:
        frames: Numpy array (T, H, W, 3) or (T, 3) mean colors.
        roi: Optional (x, y, w, h). If None, assumes frames are already cropped or means.
        
    Returns:
        rPPG liveness confidence score [0.0, 1.0]. 
    """
    # 1. Preprocessing
    if frames.ndim == 4:
        # If full frames, compute spatial mean of ROI
        if roi:
            x, y, w, h = roi
            frames = frames[:, y:y+h, x:x+w, :]
        # Spatial averaging: (T, H, W, 3) -> (T, 3)
        mean_rgb = np.mean(frames, axis=(1, 2))
    else:
        mean_rgb = frames

    T = mean_rgb.shape[0]
    if T < 30: # Need minimum buffer
        return 0.0

    # 2. POS Algorithm (Wang et al. 2017)
    # Temporal normalization
    mean_color = np.mean(mean_rgb, axis=0)
    diag_mean = np.diag(mean_color)
    C_norm = np.dot(mean_rgb, np.linalg.inv(diag_mean)) - 1
    
    # Projection axes
    S1 = C_norm[:, 1] - C_norm[:, 2]
    S2 = C_norm[:, 1] + C_norm[:, 2] - 2 * C_norm[:, 0]
    
    # Alpha tuning
    std_s1 = np.std(S1)
    std_s2 = np.std(S2)
    
    if std_s2 < 1e-6:
        alpha = 0
    else:
        alpha = std_s1 / std_s2
        
    P = S1 + alpha * S2
    
    # 3. Frequency Analysis (Liveness Score)
    # Bandpass filter [0.7Hz (42bpm) - 4Hz (240bpm)]
    fps = 30.0
    nyquist = fps / 2
    b, a = scipy.signal.butter(3, [0.7/nyquist, 4.0/nyquist], btype='band')
    P_filtered = scipy.signal.filtfilt(b, a, P)
    
    # Calculate SNR or Peak Energy as liveness score
    freqs, psd = scipy.signal.welch(P_filtered, fs=fps, nperseg=T)
    
    max_power = np.max(psd)
    total_power = np.sum(psd)
    
    if total_power < 1e-6:
        return 0.0
        
    # Liveness Metric: SNR > 0.3 is usually strong pulse
    snr = max_power / total_power
    prob = np.clip(snr * 3.0, 0.0, 1.0)
    
    return float(prob)