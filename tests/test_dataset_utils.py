"""
Tests for dataset_utils module.

Tests folder structure creation and basic utilities.
"""

import pytest
import tempfile
import shutil
from pathlib import Path

from src.dataset_utils import create_folder_structure


def test_create_folder_structure():
    """Test that create_folder_structure creates expected directories."""
    # Create a temporary directory for testing
    with tempfile.TemporaryDirectory() as tmpdir:
        base_dir = Path(tmpdir) / "test_data"
        
        # Create folder structure
        create_folder_structure(str(base_dir))
        
        # Verify folders were created
        assert (base_dir / "raw" / "bonafide").exists(), "bonafide folder should exist"
        assert (base_dir / "raw" / "spoof").exists(), "spoof folder should exist"
        assert (base_dir / "processed").exists(), "processed folder should exist"
        
        # Cleanup handled by tempfile


def test_create_folder_structure_idempotent():
    """Test that create_folder_structure can be called multiple times safely."""
    with tempfile.TemporaryDirectory() as tmpdir:
        base_dir = Path(tmpdir) / "test_data"
        
        # Call twice
        create_folder_structure(str(base_dir))
        create_folder_structure(str(base_dir))
        
        # Should still work and folders should exist
        assert (base_dir / "raw" / "bonafide").exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

