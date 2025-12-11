"""
Setup script for DesiLiveness package.

Allows installation in editable mode: pip install -e .
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="desi-liveness",
    version="0.1.0",
    description="Mobile face liveness detection system",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="DesiLiveness Contributors",
    url="https://github.com/yourusername/desi-liveness",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "tensorflow>=2.18.0",
        "numpy>=1.26.0",
        "opencv-python>=4.9.0",
        "pillow>=10.2.0",
        "matplotlib>=3.8.0",
        "tqdm>=4.66.0",
    ],
    extras_require={
        "dev": [
            "pytest>=8.2.0",
            "pytest-cov>=4.1.0",
            "flake8>=7.0.0",
            "black>=24.2.0",
        ],
        "colab": [
            # Colab-specific extras if needed
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)

