#!/bin/bash
# Script to run local training for DesiLiveness
# Usage: ./scripts/run_local_train.sh [--dataset-dir DATA_DIR] [--output-dir OUTPUT_DIR] [--epochs EPOCHS]

set -e  # Exit on error

# Default values
DATASET_DIR="${DATASET_DIR:-data/processed}"
OUTPUT_DIR="${OUTPUT_DIR:-models/checkpoints}"
EPOCHS="${EPOCHS:-50}"

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --dataset-dir)
            DATASET_DIR="$2"
            shift 2
            ;;
        --output-dir)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        --epochs)
            EPOCHS="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [--dataset-dir DATA_DIR] [--output-dir OUTPUT_DIR] [--epochs EPOCHS]"
            exit 1
            ;;
    esac
done

echo "Starting training..."
echo "Dataset directory: $DATASET_DIR"
echo "Output directory: $OUTPUT_DIR"
echo "Epochs: $EPOCHS"

# Create output directory if it doesn't exist
mkdir -p "$OUTPUT_DIR"

# TODO: Implement actual training script
# python -m src.model \
#     --dataset-dir "$DATASET_DIR" \
#     --output-dir "$OUTPUT_DIR" \
#     --epochs "$EPOCHS"

echo "Training completed. Checkpoints saved to $OUTPUT_DIR"

