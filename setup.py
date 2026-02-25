from setuptools import find_packages, setup


setup(
    name="hand-gesture-controller",
    version="0.1.0",
    description="Real-time hand gesture controller with optional LSTM model training",
    packages=find_packages(include=["src", "src.*"]),
    include_package_data=True,
    install_requires=[
        "opencv-contrib-python==4.11.0.86",
        "mediapipe==0.10.21",
        "numpy==1.26.4",
        "pyautogui",
        "PyYAML",
        "torch",
        "scikit-learn",
        "PyQt5",
    ],
    entry_points={
        "console_scripts": [
            "hand-gesture-controller=src.main:main",
            "collect-gestures=src.data.collect_gestures:main",
            "train-gesture-model=src.models.train_model:main",
        ]
    },
    python_requires=">=3.10",
)
