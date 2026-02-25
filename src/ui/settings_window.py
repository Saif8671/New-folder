from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, 
                             QLabel, QSlider, QComboBox, QCheckBox, QPushButton,
                             QGroupBox, QSpinBox, QDoubleSpinBox, QFormLayout,
                             QScrollArea, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor

class SettingsPanel(QWidget):
    settings_changed = pyqtSignal(dict)
    
    def __init__(self, config: dict = None):
        super().__init__()
        self.config = config or {}
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        tabs = QTabWidget()
        
        tabs.addTab(self.create_general_tab(), "General")
        tabs.addTab(self.create_mouse_tab(), "Mouse")
        tabs.addTab(self.create_gestures_tab(), "Gestures")
        tabs.addTab(self.create_advanced_tab(), "Advanced")
        
        layout.addWidget(tabs)
        
        buttons_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.save_settings)
        
        self.reset_btn = QPushButton("Reset to Defaults")
        self.reset_btn.clicked.connect(self.reset_to_defaults)
        
        buttons_layout.addWidget(self.save_btn)
        buttons_layout.addWidget(self.reset_btn)
        
        layout.addLayout(buttons_layout)
        self.setLayout(layout)
    
    def create_general_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        
        self.camera_id = QSpinBox()
        self.camera_id.setRange(0, 5)
        self.camera_id.setValue(self.config.get("camera_id", 0))
        layout.addRow("Camera ID:", self.camera_id)
        
        self.window_title = QComboBox()
        self.window_title.addItems(["Hand Gesture Controller", "Virtual Mouse", "Custom"])
        layout.addRow("Window Title:", self.window_title)
        
        self.fps_display = QCheckBox("Show FPS")
        self.fps_display.setChecked(self.config.get("fps_display", True))
        layout.addRow("FPS Display:", self.fps_display)
        
        self.overlay_enabled = QCheckBox("Enable Overlay")
        self.overlay_enabled.setChecked(self.config.get("overlay_enabled", True))
        layout.addRow("Overlay:", self.overlay_enabled)
        
        widget.setLayout(layout)
        return widget
    
    def create_mouse_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        
        self.smoothing = QDoubleSpinBox()
        self.smoothing.setRange(0.05, 1.0)
        self.smoothing.setSingleStep(0.05)
        self.smoothing.setValue(self.config.get("smoothing_factor", 0.2))
        layout.addRow("Smoothing Factor:", self.smoothing)
        
        self.mouse_sensitivity = QDoubleSpinBox()
        self.mouse_sensitivity.setRange(0.1, 3.0)
        self.mouse_sensitivity.setSingleStep(0.1)
        self.mouse_sensitivity.setValue(self.config.get("mouse_sensitivity", 1.0))
        layout.addRow("Mouse Sensitivity:", self.mouse_sensitivity)
        
        self.click_cooldown = QDoubleSpinBox()
        self.click_cooldown.setRange(0.1, 2.0)
        self.click_cooldown.setSingleStep(0.05)
        self.click_cooldown.setValue(self.config.get("click_cooldown", 0.35))
        layout.addRow("Click Cooldown (s):", self.click_cooldown)
        
        self.left_click_gesture = QComboBox()
        self.left_click_gesture.addItems(["INDEX_MIDDLE", "FINGER_CLICK", "TAP"])
        layout.addRow("Left Click Gesture:", self.left_click_gesture)
        
        self.right_click_gesture = QComboBox()
        self.right_click_gesture.addItems(["INDEX_MIDDLE_RING", "TWO_FINGER_TAP"])
        layout.addRow("Right Click Gesture:", self.right_click_gesture)
        
        widget.setLayout(layout)
        return widget
    
    def create_gestures_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        
        self.scroll_gesture = QComboBox()
        self.scroll_gesture.addItems(["PALM_OPEN", "FIVE_FINGERS", "PALM_UP"])
        layout.addRow("Scroll Gesture:", self.scroll_gesture)
        
        self.scroll_sensitivity = QDoubleSpinBox()
        self.scroll_sensitivity.setRange(0.5, 5.0)
        self.scroll_sensitivity.setSingleStep(0.1)
        self.scroll_sensitivity.setValue(self.config.get("scroll_sensitivity", 1.5))
        layout.addRow("Scroll Sensitivity:", self.scroll_sensitivity)
        
        self.volume_gesture = QComboBox()
        self.volume_gesture.addItems(["THUMB_INDEX", "PINCH", "TWO_FINGERS"])
        layout.addRow("Volume Gesture:", self.volume_gesture)
        
        self.volume_up_threshold = QSpinBox()
        self.volume_up_threshold.setRange(50, 150)
        self.volume_up_threshold.setValue(self.config.get("volume_up_threshold", 70))
        layout.addRow("Volume Up Threshold:", self.volume_up_threshold)
        
        self.volume_down_threshold = QSpinBox()
        self.volume_down_threshold.setRange(20, 100)
        self.volume_down_threshold.setValue(self.config.get("volume_down_threshold", 40))
        layout.addRow("Volume Down Threshold:", self.volume_down_threshold)
        
        self.volume_cooldown = QDoubleSpinBox()
        self.volume_cooldown.setRange(0.1, 2.0)
        self.volume_cooldown.setSingleStep(0.1)
        self.volume_cooldown.setValue(self.config.get("volume_cooldown", 0.5))
        layout.addRow("Volume Cooldown (s):", self.volume_cooldown)
        
        widget.setLayout(layout)
        return widget
    
    def create_advanced_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        
        self.max_hands = QSpinBox()
        self.max_hands.setRange(1, 2)
        self.max_hands.setValue(self.config.get("max_num_hands", 2))
        layout.addRow("Max Hands:", self.max_hands)
        
        self.detection_conf = QDoubleSpinBox()
        self.detection_conf.setRange(0.3, 1.0)
        self.detection_conf.setSingleStep(0.05)
        self.detection_conf.setValue(self.config.get("min_detection_confidence", 0.75))
        layout.addRow("Detection Confidence:", self.detection_conf)
        
        self.tracking_conf = QDoubleSpinBox()
        self.tracking_conf.setRange(0.3, 1.0)
        self.tracking_conf.setSingleStep(0.05)
        self.tracking_conf.setValue(self.config.get("min_tracking_confidence", 0.75))
        layout.addRow("Tracking Confidence:", self.tracking_conf)
        
        self.debug_mode = QCheckBox("Enable Debug Mode")
        self.debug_mode.setChecked(self.config.get("debug_mode", False))
        layout.addRow("Debug:", self.debug_mode)
        
        self.landmark_display = QCheckBox("Show Landmarks")
        self.landmark_display.setChecked(self.config.get("landmark_display", True))
        layout.addRow("Landmarks:", self.landmark_display)
        
        widget.setLayout(layout)
        return widget
    
    def get_settings(self) -> dict:
        return {
            "camera_id": self.camera_id.value(),
            "window_title": self.window_title.currentText(),
            "fps_display": self.fps_display.isChecked(),
            "overlay_enabled": self.overlay_enabled.isChecked(),
            "smoothing_factor": self.smoothing.value(),
            "mouse_sensitivity": self.mouse_sensitivity.value(),
            "click_cooldown": self.click_cooldown.value(),
            "scroll_sensitivity": self.scroll_sensitivity.value(),
            "volume_up_threshold": self.volume_up_threshold.value(),
            "volume_down_threshold": self.volume_down_threshold.value(),
            "volume_cooldown": self.volume_cooldown.value(),
            "max_num_hands": self.max_hands.value(),
            "min_detection_confidence": self.detection_conf.value(),
            "min_tracking_confidence": self.tracking_conf.value(),
            "debug_mode": self.debug_mode.isChecked(),
            "landmark_display": self.landmark_display.isChecked(),
        }
    
    def save_settings(self):
        settings = self.get_settings()
        self.settings_changed.emit(settings)
    
    def reset_to_defaults(self):
        default_config = {
            "camera_id": 0,
            "window_title": "Hand Gesture Controller",
            "fps_display": True,
            "overlay_enabled": True,
            "smoothing_factor": 0.2,
            "mouse_sensitivity": 1.0,
            "click_cooldown": 0.35,
            "scroll_sensitivity": 1.5,
            "volume_up_threshold": 70,
            "volume_down_threshold": 40,
            "volume_cooldown": 0.5,
            "max_num_hands": 2,
            "min_detection_confidence": 0.75,
            "min_tracking_confidence": 0.75,
            "debug_mode": False,
            "landmark_display": True,
        }
        self.config = default_config
        self.init_ui()

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hand Gesture Controller - Settings")
        self.setGeometry(100, 100, 500, 600)
        
        layout = QVBoxLayout()
        
        title = QLabel("Settings")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        self.settings_panel = SettingsPanel()
        layout.addWidget(self.settings_panel)
        
        self.setLayout(layout)

if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
