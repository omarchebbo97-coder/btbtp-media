set -e
mkdir -p /home/claude/edit/models/omni; cd /home/claude/edit/models
[ -f hs.onnx ] || curl -sL -o hs.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net_human_seg.onnx
F=sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12
[ -d omni/$F ] || { curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$F.tar.bz2 | tar xj -C omni; }
pip install -q --break-system-packages sherpa_onnx onnxruntime opencv-python-headless playwright scipy pillow; pip install -q --break-system-packages --no-deps ai-edge-litert
if [ ! -f face_landmark.tflite ]; then T=$(mktemp -d); pip download -q --no-deps --python-version 3.12 --platform manylinux_2_28_x86_64 --only-binary=:all: -d $T mediapipe==0.10.21; unzip -o -j -q $T/mediapipe-*.whl mediapipe/modules/face_landmark/face_landmark.tflite -d .; fi
ls -la
