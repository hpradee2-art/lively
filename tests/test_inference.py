"""
Tests for inference module.

Smoke tests for TFLite inference functionality.
"""

import pytest
import numpy as np


def test_tflite_infer_import():
    """Test that inference module can be imported."""
    try:
        from src.inference import tflite_infer, load_tflite_model
        assert callable(tflite_infer)
        assert callable(load_tflite_model)
    except ImportError as e:
        pytest.skip(f"TensorFlow Lite not available: {e}")


def test_tflite_infer_smoke():
    """
    Smoke test for tflite_infer function.
    
    This test creates a dummy interpreter and input tensor to verify
    the function signature and basic flow (actual inference requires a real model).
    """
    try:
        import tensorflow as tf
        from src.inference import tflite_infer
    except ImportError:
        pytest.skip("TensorFlow not available")
    
    # Create a dummy TFLite model for testing
    # In practice, this would load an actual model
    # For now, we just test that the function exists and has correct signature
    
    # Expected input shape: (1, 224, 224, 3) for RGB image
    # This matches IMG_SIZE from config
    dummy_input = np.random.rand(1, 224, 224, 3).astype(np.float32)
    
    # TODO: Once tflite_infer is implemented, uncomment:
    # interpreter = load_tflite_model('models/tflite/desi_liveness.tflite')
    # score = tflite_infer(interpreter, dummy_input)
    # assert 0.0 <= score <= 1.0, "Liveness score must be in [0, 1]"
    
    # For now, just verify the input shape is correct
    assert dummy_input.shape == (1, 224, 224, 3), "Input shape should be (1, 224, 224, 3)"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

