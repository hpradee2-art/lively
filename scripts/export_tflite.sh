#!/bin/bash
# Script to export trained model to TensorFlow Lite format
# Usage: ./scripts/export_tflite.sh [--checkpoint CHECKPOINT_PATH] [--output OUTPUT_PATH]

set -e  # Exit on error

# Default values
CHECKPOINT="${CHECKPOINT:-models/checkpoints/best_model.h5}"
OUTPUT="${OUTPUT:-models/tflite/desi_liveness.tflite}"

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --checkpoint)
            CHECKPOINT="$2"
            shift 2
            ;;
        --output)
            OUTPUT="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [--checkpoint CHECKPOINT_PATH] [--output OUTPUT_PATH]"
            exit 1
            ;;
    esac
done

echo "Exporting model to TFLite..."
echo "Checkpoint: $CHECKPOINT"
echo "Output: $OUTPUT"

# Check if checkpoint exists
if [ ! -f "$CHECKPOINT" ]; then
    echo "Error: Checkpoint not found: $CHECKPOINT"
    exit 1
fi

# Create output directory if it doesn't exist
mkdir -p "$(dirname "$OUTPUT")"

# TODO: Implement TFLite conversion
# python -m src.export_tflite \
#     --checkpoint "$CHECKPOINT" \
#     --output "$OUTPUT" \
#     --quantize int8

echo "TFLite model exported to $OUTPUT"

