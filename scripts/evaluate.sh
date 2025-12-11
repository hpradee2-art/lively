#!/bin/bash
# Script to evaluate model and generate APCER/BPCER metrics
# Usage: ./scripts/evaluate.sh [--model MODEL_PATH] [--test-dir TEST_DIR] [--output OUTPUT_DIR]

set -e  # Exit on error

# Default values
MODEL="${MODEL:-models/tflite/desi_liveness.tflite}"
TEST_DIR="${TEST_DIR:-data/test}"
OUTPUT_DIR="${OUTPUT_DIR:-results}"

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --model)
            MODEL="$2"
            shift 2
            ;;
        --test-dir)
            TEST_DIR="$2"
            shift 2
            ;;
        --output)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [--model MODEL_PATH] [--test-dir TEST_DIR] [--output OUTPUT_DIR]"
            exit 1
            ;;
    esac
done

echo "Evaluating model..."
echo "Model: $MODEL"
echo "Test directory: $TEST_DIR"
echo "Output directory: $OUTPUT_DIR"

# Check if model exists
if [ ! -f "$MODEL" ]; then
    echo "Error: Model not found: $MODEL"
    exit 1
fi

# Check if test directory exists
if [ ! -d "$TEST_DIR" ]; then
    echo "Error: Test directory not found: $TEST_DIR"
    exit 1
fi

# Create output directory if it doesn't exist
mkdir -p "$OUTPUT_DIR"

# TODO: Implement evaluation script
# python -m src.evaluate \
#     --model "$MODEL" \
#     --test-dir "$TEST_DIR" \
#     --output "$OUTPUT_DIR"

# Expected output files:
# - results/apcer_bpcer.txt
# - results/confusion_matrix.png
# - results/roc_curve.png
# - results/detailed_results.csv

echo "Evaluation completed. Results saved to $OUTPUT_DIR"

