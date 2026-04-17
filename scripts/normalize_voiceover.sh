#!/usr/bin/env bash
if [ -z "$1" ]; then
    echo "Usage: $0 <input_wav_or_mp3>"
    exit 1
fi

uv run python scripts/normalize_voiceover.py "$1"
