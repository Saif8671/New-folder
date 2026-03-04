<div align="center">

# 🖐️ Hand Gesture Controller

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=google&logoColor=white)](https://mediapipe.dev)
[![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

> Control your computer with your hands — no mouse, no keyboard.  
> Real-time gesture recognition powered by **MediaPipe**, **OpenCV**, and an optional **PyTorch LSTM** model.

![Demo GIF](https://via.placeholder.com/900x450/0d1117/58a6ff?text=Demo+GIF+Here)
*(Replace with an actual screen recording or GIF)*

</div>

---

## ✨ Features

### 🎮 Control Modes

| Mode | Key | What it does |
|---|---|---|
| 🖱️ Normal | `N` | Mouse movement, clicking, scrolling, volume control |
| 🎨 Drawing | `D` | Air canvas — draw in mid-air with your finger |
| 📽️ Presentation | `P` | Slide navigation and laser pointer simulation |
| 🕹️ Gaming | `G` | Map gestures to game inputs |

### 🤌 Recognized Gestures
- **Mouse move** — index finger position maps to cursor
- **Left / Right click** — finger pinch combos
- **Scroll** — two-finger swipe up/down
- **Volume control** — thumb-index distance

### 🧠 ML Layer (Optional)
- PyTorch **LSTM** model for sequence-based gesture classification
- Custom gesture data collection pipeline
- Trainable on your own gesture vocabulary

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=flat&logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-FFD43B?style=flat&logo=python&logoColor=black)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat&logo=pytest&logoColor=white)

---

## 📂 Project Structure
```
hand-gesture-controller/
├── src/
│   ├── main.py                    # App entry point
│   ├── core/
│   │   ├── detection.py           # MediaPipe hand tracking
│   │   ├── classification.py      # Rule-based gesture logic
│   │   ├── action_executor.py     # OS-level action dispatch
│   │   └── config.py              # Runtime config loader
│   ├── features/
│   │   ├── drawing.py             # Air canvas mode
│   │   ├── presentation.py        # Slide control mode
│   │   ├── gaming.py              # Gaming input mode
│   │   └── system.py              # Normal control mode
│   ├── models/
│   │   ├── lstm_model.py          # PyTorch LSTM architecture
│   │   └── train_model.py         # Training script
│   └── data/
│       └── collect_gestures.py    # Gesture data collection tool
├── config/
│   └── settings.yaml              # Runtime configuration
├── data/
│   └── gestures/                  # Collected gesture sequences
├── models/
│   └── gesture_model.pth          # Trained model checkpoint
├── tests/
├── HOW_TO_USE.md
├── requirements.txt
└── setup.py
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- Webcam
- Windows 10/11 *(Linux/macOS may need input library adjustments)*

### 1. Clone & Set Up Environment
```powershell
git clone https://github.com/Saif8671/hand-gesture-controller.git
cd hand-gesture-controller

python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 2. Optional — Editable Install
```powershell
pip install -e .
```

### 3. Run
```powershell
python src/main.py
```

Your webcam will activate. Use the keyboard shortcuts below to switch modes.

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|---|---|
| `N` | Normal control mode |
| `D` | Drawing (air canvas) mode |
| `P` | Presentation mode |
| `G` | Gaming mode |
| `ESC` | Exit |

> 📖 For detailed hand/finger gesture mappings, see **[HOW_TO_USE.md](HOW_TO_USE.md)**

---

## 🗂️ Collect Custom Gesture Data
```powershell
python src/data/collect_gestures.py
```

Sequences are saved to `data/gestures/`. Use this to build a custom gesture vocabulary for LSTM training.

---

## 🧠 Train the LSTM Model
```powershell
python src/models/train_model.py --data data/gestures --epochs 20 --batch 16
```

The trained checkpoint is saved to `models/gesture_model.pth` and automatically loaded at runtime if present.

---

## 🧪 Testing
```powershell
pytest -q
```

---

## 🗺️ Roadmap

- [ ] Train/validation/test split with stratification
- [ ] Persist label encoder mapping alongside model checkpoint
- [ ] Confidence threshold + temporal smoothing for ML inference
- [ ] Non-camera unit tests for gesture classification rules
- [ ] GitHub Actions CI for lint + tests
- [ ] Calibration wizard for user-specific gesture thresholds
- [ ] Linux / macOS input backend support
- [ ] Multi-hand gesture combos

---

## 🤝 Contributing

1. Fork the repo
2. Create a branch: `git checkout -b feat/your-feature`
3. Commit: `git commit -m "feat: describe your change"`
4. Push and open a PR

---

## 📄 License

MIT © [Saif ur Rahman](https://github.com/Saif8671)

---

<div align="center">

Built with 🖐️ and way too much caffeine.

[![GitHub](https://img.shields.io/badge/GitHub-Saif8671-100000?style=flat&logo=github)](https://github.com/Saif8671)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-00C7B7?style=flat&logo=netlify)](https://saif-portfolio8671.netlify.app)

</div>
