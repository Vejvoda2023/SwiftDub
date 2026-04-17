#!/usr/bin/env bash

# This script assumes you are inside the 'vendor/CosyVoice' directory or we cd into it.
PORT=${1:-50000}

if [ ! -d "vendor/CosyVoice" ]; then
    echo "Error: vendor/CosyVoice not found. Please initialize the submodule or clone the repository."
    exit 1
fi

cd vendor/CosyVoice
echo "Starting CosyVoice independent webui on port $PORT..."
export PYTHONPATH=$(pwd):$PYTHONPATH

# CosyVoice uses gradio as well
# Run it using the project's uv environment
uv run python webui.py --port $PORT --model_dir ../../models/cosyvoice/CosyVoice2-0.5B
