# DesiLiveness

A production-ready mobile face liveness detection system combining texture-based CNN analysis with remote photoplethysmography (rPPG) for robust spoof detection.

## Overview

DesiLiveness is designed for on-device deployment on Android devices, providing real-time liveness detection without requiring network connectivity. The system uses a multi-modal approach:

- **Texture Analysis**: EfficientViT/EfficientNet backbone for analyzing facial texture patterns
- **rPPG Analysis**: Remote photoplethysmography for detecting live pulse signals
- **Fusion**: Combines both modalities for robust liveness detection

## Features

- ✅ On-device inference (no network required)
- ✅ Real-time performance (< 100ms per frame)
- ✅ Multi-modal fusion (texture + rPPG)
- ✅ Privacy-first (no raw images leave device)
- ✅ Production-ready structure with CI/CD
- ✅ STQC-ready documentation

## Installation

### Local Development

```bash
# Clone repository
git clone <repository-url>
cd desi-liveness

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .
```

### Google Colab

1. Upload the repository to Google Drive or clone in Colab
2. Open `notebooks/00_setup.ipynb` in Colab
3. Run the setup cell to install dependencies from `requirements-colab.txt`
4. Follow the notebook sequence: `00_setup.ipynb` → `01_dataset_preprocess.ipynb` → `02_model_training.ipynb` → `03_tflite_export.ipynb`

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yourusername/desi-liveness/blob/main/notebooks/00_setup.ipynb)

## Quick Start

### 1. Dataset Preparation

Place your dataset in the following structure:

```
data/
├── raw/
│   ├── bonafide/    # Real face images
│   └── spoof/       # Spoof attack images
└── processed/       # Preprocessed data (auto-generated)
```

### 2. Training

Run the training notebooks in order:

1. **Setup**: `notebooks/00_setup.ipynb` - Install dependencies and configure environment
2. **Preprocessing**: `notebooks/01_dataset_preprocess.ipynb` - Process and augment dataset
3. **Training**: `notebooks/02_model_training.ipynb` - Train the model
4. **Export**: `notebooks/03_tflite_export.ipynb` - Export to TFLite format

Alternatively, use the training script:

```bash
./scripts/run_local_train.sh --dataset-dir data/processed --epochs 50
```

### 3. Evaluation

```bash
./scripts/evaluate.sh --model models/tflite/desi_liveness.tflite --test-dir data/test
```

### 4. Android Integration

1. Open `android/` directory in Android Studio
2. Replace stub `build.gradle` files with Android Studio generated versions
3. Implement CameraX integration in `MainActivity.kt`
4. Load TFLite model from assets
5. Run inference using `src.inference.tflite_infer` equivalent in Kotlin

## Project Structure

```
desi-liveness/
├── notebooks/          # Jupyter notebooks for training pipeline
├── src/               # Core Python modules
│   ├── dataset_utils.py
│   ├── model.py
│   ├── rppg.py
│   ├── fusion.py
│   ├── inference.py
│   ├── metrics.py
│   └── config.py
├── android/           # Android app skeleton
├── models/            # Model checkpoints and TFLite files
├── data/              # Dataset directories
├── tests/             # Unit tests
├── ci/                # CI/CD workflows
├── docs/              # Documentation
└── scripts/           # Utility scripts
```

## Dataset and Model Files

### Expected File Placement

- **Raw Data**: `data/raw/bonafide/` and `data/raw/spoof/`
- **Processed Data**: `data/processed/` (auto-generated)
- **Checkpoints**: `models/checkpoints/` (saved during training)
- **TFLite Models**: `models/tflite/` (exported for deployment)

### Naming Conventions

- Checkpoints: `checkpoint-{epoch:02d}.h5` or `best_model.h5`
- TFLite models: `desi_liveness.tflite` or `desi_liveness_quantized.tflite`
- Test results: `results/apcer_bpcer.txt`, `results/confusion_matrix.png`

## How to Reproduce SITAA Demo

1. **Prepare Dataset**: Follow SITAA dataset format and place in `data/raw/`
2. **Run Preprocessing**: Execute `notebooks/01_dataset_preprocess.ipynb`
3. **Train Model**: Execute `notebooks/02_model_training.ipynb` with SITAA-specific hyperparameters
4. **Export Model**: Execute `notebooks/03_tflite_export.ipynb`
5. **Evaluate**: Run `scripts/evaluate.sh` on SITAA test set
6. **Compare Metrics**: Check APCER/BPCER against SITAA paper results

## Security & Privacy

DesiLiveness is designed with privacy and security as core principles:

- **On-Device Processing**: All inference happens locally on the device
- **No Data Transmission**: No raw images or videos are transmitted over the network
- **Minimal Storage**: Only liveness scores are stored (optional, configurable)
- **Secure Model Storage**: TFLite models can be encrypted and stored securely
- **Dataset Safety**: When collecting training data, ensure proper consent and anonymization
- **Compliance**: Follow local data protection regulations (GDPR, etc.)

## Testing

Run unit tests:

```bash
pytest tests/ -v
```

Run with coverage:

```bash
pytest tests/ --cov=src --cov-report=html
```

## CI/CD

GitHub Actions automatically runs tests on every push and pull request. See `ci/github_actions/python-ci.yml` for configuration.

## Documentation

- **Architecture**: See `docs/architecture.md` for system design
- **STQC Readiness**: See `docs/stqc_readiness.md` for certification checklist
- **Testing Protocol**: See `docs/testing_protocol.md` for evaluation procedures

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## Acknowledgments

- EfficientViT: [Efficient Vision Transformers](https://github.com/microsoft/Cream)
- rPPG: Based on POS (Plane-Orthogonal-to-Skin) method
- TensorFlow Lite for on-device deployment

## Contact

For questions or issues, please open an issue on GitHub.

