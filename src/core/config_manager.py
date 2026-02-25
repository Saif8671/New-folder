import yaml
import os
from typing import Any, Dict, Optional

class ConfigManager:
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path
        self.config = {}
        
        if config_path and os.path.exists(config_path):
            self.load_config(config_path)
        else:
            self.load_default_config()
    
    def load_config(self, path: str) -> None:
        """Load configuration from YAML file"""
        try:
            with open(path, 'r') as f:
                self.config = yaml.safe_load(f)
        except Exception as e:
            print(f"Error loading config: {e}")
            self.load_default_config()
    
    def load_default_config(self) -> None:
        """Load default configuration"""
        self.config = {
            "window_title": "Hand Gesture Controller",
            "camera_id": 0,
            "smoothing_factor": 0.2,
            "max_smoothing_error": 5,
            "click_cooldown": 0.35,
            "scroll_cooldown": 0.2,
            "volume_cooldown": 0.5,
            "max_num_hands": 2,
            "min_detection_confidence": 0.75,
            "min_tracking_confidence": 0.75,
            "mouse_sensitivity": 1.0,
            "mouse_smoothing": True,
            "scroll_sensitivity": 1.5,
            "volume_up_threshold": 70,
            "volume_down_threshold": 40,
            "overlay_enabled": True,
            "debug_mode": False,
            "fps_display": True,
            "landmark_display": True,
            "max_frame_rate": 30
        }
    
    def save_config(self, path: str) -> None:
        """Save configuration to YAML file"""
        try:
            with open(path, 'w') as f:
                yaml.dump(self.config, f, default_flow_style=False)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value"""
        self.config[key] = value
    
    def get_all(self) -> Dict:
        """Get all configuration"""
        return self.config
    
    def update(self, updates: Dict) -> None:
        """Update multiple configuration values"""
        self.config.update(updates)
    
    def get_profile(self, hand: str) -> Dict:
        """Get gesture profile for specific hand"""
        profiles = self.config.get("profiles", {})
        return profiles.get(hand, {})
    
    def get_gesture_action(self, hand: str, gesture: str) -> str:
        """Get action mapped to gesture for specific hand"""
        profile = self.get_profile(hand)
        gestures = profile.get("gestures", {})
        return gestures.get(gesture, "NONE")
