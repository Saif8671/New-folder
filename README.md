# Hand Gesture Controller

Real-time hand gesture controller using MediaPipe and OpenCV, with optional LSTM-based gesture model training.

## Features

- Real-time hand tracking from webcam
- Rule-based gesture recognition for:
- Mouse movement
- Left/right click
- Scroll
- Volume control
- Multiple modes:
- Normal control mode
- Drawing (air canvas) mode
- Presentation mode
- Gaming mode
- Optional sequence model training using PyTorch LSTM

## Project Structure

- `src/main.py`: app entry point
- `src/core/`: detection, classification, action execution, config
- `src/features/`: drawing/presentation/gaming/system modes
- `src/models/`: LSTM model and training script
- `src/data/collect_gestures.py`: gesture data collection tool
- `config/settings.yaml`: runtime configuration
- `tests/`: test suite

## Setup

1. Create and activate virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Optional editable install:

```powershell
pip install -e .
```

## Run Application

```powershell
python src/main.py
```

Detailed controls (which hand/fingers to use): `HOW_TO_USE.md`

Keyboard shortcuts:

- `D`: Drawing mode
- `P`: Presentation mode
- `G`: Gaming mode
- `N`: Normal mode
- `ESC`: Exit

## Collect Gesture Data

```powershell
python src/data/collect_gestures.py
```

Data is saved in `data/gestures/`.

## Train Model

```powershell
python src/models/train_model.py --data data/gestures --epochs 20 --batch 16
```

Model checkpoint is saved to `models/gesture_model.pth`.

## Test

Run all tests:

```powershell
pytest -q
```

## Enhancement Suggestions

- Add proper train/validation/test split with stratification.
- Persist label encoder mapping with model checkpoint.
- Add confidence threshold and temporal smoothing for ML inference.
- Add non-camera unit tests for gesture classification rules.
- Add CI (GitHub Actions) for lint + tests.
- Add calibration wizard for user-specific gesture thresholds.
