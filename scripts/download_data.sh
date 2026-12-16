#!/usr/bin/env bash
# Download the Sparkov synthetic fraud dataset into data/raw/.
# Needs a Kaggle API token at ~/.kaggle/access_token (outside this repo).
set -euo pipefail

cd "$(dirname "$0")/.."
kaggle datasets download kartik2112/fraud-detection -p data/raw --unzip
ls -lh data/raw