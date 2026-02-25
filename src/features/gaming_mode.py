import pyautogui
import time
from typing import Dict, List, Tuple

class GamingMode:
    def __init__(self):
        self.enabled = False
        
        self.last_action_time = 0
        self.action_cooldown = 0.15
        
        self.default_bindings = {
            "INDEX_ONLY": "w",
            "THUMB_INDEX": "space",
            "INDEX_MIDDLE": "e",
            "INDEX_MIDDLE_RING": "q",
            "PALM_OPEN": "shift",
            "FIST": "ctrl",
            "PEACE": "1",
            "THUMBS_UP": "tab",
        }
        
        self.bindings = self.default_bindings.copy()
        
        self.tilt_enabled = False
        self.tilt_sensitivity = 2.0
        
    def toggle(self):
        """Toggle gaming mode"""
        self.enabled = not self.enabled
        if self.enabled:
            print("Gaming Mode: ON")
            print("Controls: See custom_bindings.json")
        else:
            print("Gaming Mode: OFF")
        return self.enabled
    
    def load_custom_bindings(self, bindings: Dict[str, str]):
        """Load custom key bindings"""
        self.bindings = {**self.default_bindings, **bindings}
    
    def reset_bindings(self):
        """Reset to default bindings"""
        self.bindings = self.default_bindings.copy()
    
    def press_key(self, key: str):
        """Press a key with cooldown"""
        now = time.time()
        if now - self.last_action_time > self.action_cooldown:
            try:
                pyautogui.press(key)
                self.last_action_time = now
                return True
            except:
                pass
        return False
    
    def hold_key(self, key: str, duration: float = 0.1):
        """Hold a key for specified duration"""
        try:
            pyautogui.keyDown(key)
            time.sleep(duration)
            pyautogui.keyUp(key)
            return True
        except:
            return False
    
    def process_gesture(self, gesture: str, landmarks: List = None) -> str:
        """Process gesture for gaming control"""
        if not self.enabled:
            return "NONE"
        
        if gesture in self.bindings:
            key = self.bindings[gesture]
            if self.press_key(key):
                return f"Pressed: {key}"
        
        return "NONE"
    
    def get_hand_tilt(self, landmarks: List[Tuple]) -> Tuple[float, float]:
        """Calculate hand tilt from landmarks"""
        if not landmarks or len(landmarks) < 21:
            return 0.0, 0.0
        
        wrist = landmarks[0]
        middle_base = landmarks[9]
        
        dx = middle_base[1] - wrist[1]
        dy = middle_base[2] - wrist[2]
        
        return dx * self.tilt_sensitivity, dy * self.tilt_sensitivity
    
    def process_tilt_movement(self, landmarks: List) -> str:
        """Process hand tilt for movement"""
        if not self.enabled or not self.tilt_enabled:
            return "NONE"
        
        tilt_x, tilt_y = self.get_hand_tilt(tremds)
        
        threshold = 30
        
        if tilt_x > threshold:
            return "MOVE_RIGHT"
        elif tilt_x < -threshold:
            return "MOVE_LEFT"
        elif tilt_y > threshold:
            return "MOVE_DOWN"
        elif tilt_y < -threshold:
            return "MOVE_UP"
        
        return "NONE"
    
    def get_available_gestures(self) -> List[str]:
        """Get list of available gestures for binding"""
        return list(self.default_bindings.keys())
    
    def get_current_bindings(self) -> Dict[str, str]:
        """Get current key bindings"""
        return self.bindings.copy()


class GameProfiles:
    PROFILES = {
        "fps": {
            "INDEX_ONLY": "w",
            "THUMB_INDEX": "space", 
            "INDEX_MIDDLE": "mouse_left",
            "INDEX_MIDDLE_RING": "mouse_right",
            "PALM_OPEN": "shift",
            "FIST": "ctrl",
            "PEACE": "1",
            "THUMBS_UP": "tab",
        },
        "racing": {
            "INDEX_ONLY": "up",
            "THUMB_INDEX": "space",
            "INDEX_MIDDLE": "right",
            "INDEX_MIDDLE_RING": "left",
            "PALM_OPEN": "down",
            "FIST": "esc",
            "PEACE": "enter",
            "THUMBS_UP": "tab",
        },
        "moba": {
            "INDEX_ONLY": "q",
            "THUMB_INDEX": "space",
            "INDEX_MIDDLE": "w",
            "INDEX_MIDDLE_RING": "e",
            "PALM_OPEN": "r",
            "FIST": "d",
            "PEACE": "f",
            "THUMBS_UP": "tab",
        },
    }
    
    @classmethod
    def get_profile(cls, name: str) -> Dict[str, str]:
        """Get gaming profile by name"""
        return cls.PROFILES.get(name, {})
    
    @classmethod
    def list_profiles(cls) -> List[str]:
        """List available profiles"""
        return list(cls.PROFILES.keys())
