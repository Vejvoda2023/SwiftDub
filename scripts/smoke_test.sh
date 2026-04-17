#!/usr/bin/env bash
set -e

echo "Running Smoke Test..."

echo "1) Checking environment..."
bash scripts/check_env.sh

echo "2) Running Kokoro Test..."
bash scripts/run_local_kokoro_test.sh

echo "3) Checking outputs directory..."
ls -lah outputs/

echo "Smoke test completed successfully."
