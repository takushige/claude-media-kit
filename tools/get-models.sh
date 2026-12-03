#!/bin/sh
# Download the CPU models for upscale.py and interpolate.py into ~/tools/models (checked with sha256), and the
# Python packages they need. Run on demand: torch CPU is a large download.
set -e
M=~/tools/models; mkdir -p "$M"
get() { [ -f "$M/$1" ] && return 0; curl -sSL --max-time 600 -o "$M/$1.part" "$2"
  [ "$(sha256sum "$M/$1.part" | cut -d' ' -f1)" = "$3" ] && mv "$M/$1.part" "$M/$1" || { rm -f "$M/$1.part"; echo "checksum failed: $1"; exit 1; }; }
get realesr-general-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth \
  8dc7edb9ac80ccdc30c3a5dca6616509367f05fbc184ad95b731f05bece96292
get rife49.onnx https://huggingface.co/yuvraj108c/rife-onnx/resolve/main/rife49_ensemble_True_scale_1_sim.onnx \
  76e4cef9ab42fa7dd4e8f6e4aba47462051e3faa969e4bca6479784fbab0ac6f
python3 -c "import torch, spandrel" 2>/dev/null || pip install -q torch --index-url https://download.pytorch.org/whl/cpu
python3 -c "import spandrel" 2>/dev/null || pip install -q spandrel
python3 -c "import onnxruntime" 2>/dev/null || pip install -q onnxruntime
echo "models ready in $M"
