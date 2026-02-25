import math
import numpy as np
import torch
from typing import List, Tuple, Dict, Optional

class GestureClassifier:
    def __init__(self, config: dict):
        self.config = config
        
        # Landmark IDs
        self.TIP_IDS = [4, 8, 12, 16, 20]
        
        # Smoothing
        self.smoothing_factor = config.get("smoothing_factor", 0.2)
        
        # ML Model
        self.ml_model = None
        self.ml_enabled = config.get("ml_enabled", False)
        self.landmark_history = []
        self.history_length = 30
        
        self.load_ml_model()
    
    def load_ml_model(self, model_path: str = "models/gesture_model.pth"):
        """Load ML model if available"""
        if not self.ml_enabled:
            return
            
        try:
            from src.models.lstm_gesture_model import GestureLSTM
            
            device = "cuda" if torch.cuda.is_available() else "cpu"
            self.ml_model = GestureLSTM()
            checkpoint = torch.load(model_path, map_location=device)
            self.ml_model.load_state_dict(checkpoint['model_state_dict'])
            self.ml_model.eval()
            print(f"ML Model loaded from {model_path}")
        except FileNotFoundError:
            print("ML model not found. Using rule-based classification.")
            self.ml_model = None
        except Exception as e:
            print(f"Error loading ML model: {e}")
            self.ml_model = None
    
    def add_to_history(self, landmarks: List) -> None:
        """Add landmarks to history for sequence-based detection"""
        if landmarks:
            flat_landmarks = []
            for lm in landmarks:
                if len(lm) >= 3:
                    flat_landmarks.extend([lm[0], lm[1], lm[2]])
                elif len(lm) >= 2:
                    flat_landmarks.extend([lm[0], lm[1], 0])
            
            self.landmark_history.append(flat_landmarks)
            
            if len(self.landmark_history) > self.history_length:
                self.landmark_history.pop()
    
    def predict_with_ml(self) -> Optional[str]:
        """Predict gesture using ML model"""
        if not self.ml_model or len(self.landmark_history) < self.history_length:
            return None
        
        try:
            sequence = np.array(self.landmark_history[-self.history_length:])
            sequence = torch.FloatTensor(sequence).unsqueeze(0)
            
            with torch.no_grad():
                output = self.ml_model(sequence)
                _, predicted = torch.max(output, 1)
            
            gestures = ["SWIPE_LEFT", "SWIPE_RIGHT", "SWIPE_UP", "SWIPE_DOWN", 
                        "PINCH", "ZOOM_IN", "ZOOM_OUT", "ROTATE_CW", "ROTATE_CCW",
                        "POINT_UP", "POINT_DOWN"]
            
            return gestures[predicted.item()]
        except Exception as e:
            return None
    
    def clear_history(self) -> None:
        """Clear landmark history"""
        self.landmark_history = []
        
    def get_fingers_up(self, landmarks: List[Tuple[int, int, int]], handedness: str) -> List[bool]:
        """Determine which fingers are up"""
        if not landmarks:
            return []
        
        fingers = []
        
        # Thumb (depends on handedness)
        if handedness == "Right":
            fingers.append(landmarks[self.TIP_IDS[0]][1] > landmarks[self.TIP_IDS[0] - 1][1])
        else:
            fingers.append(landmarks[self.TIP_IDS[0]][1] < landmarks[self.TIP_IDS[0] - 1][1])
        
        # Other fingers (index, middle, ring, pinky)
        for i in range(1, 5):
            fingers.append(landmarks[self.TIP_IDS[i]][2] < landmarks[self.TIP_IDS[i] - 2][2])
        
        return fingers
    
    def count_fingers(self, fingers: List[bool]) -> int:
        """Count number of fingers up"""
        return sum(fingers) if fingers else 0
    
    def calculate_distance(self, p1: Tuple[int, int], p2: Tuple[int, int]) -> float:
        """Calculate Euclidean distance between two points"""
        return math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    
    def classify_gesture(self, landmarks: List[Tuple[int, int, int]], handedness: str) -> str:
        """Classify hand gesture based on landmarks and handedness"""
        if not landmarks:
            return "NONE"
        
        fingers = self.get_fingers_up(landmarks, handedness)
        
        if not fingers:
            return "NONE"
        
        finger_count = self.count_fingers(fingers)
        
        # Index only - movement
        if fingers[1] and finger_count == 1:
            return "INDEX_ONLY"
        
        # Index + Middle - click
        if fingers[1] and fingers[2] and finger_count == 2:
            if not fingers[0]:
                return "INDEX_MIDDLE"
            else:
                return "THUMB_INDEX_MIDDLE"
        
        # Index + Middle + Ring - right click
        if fingers[1] and fingers[2] and fingers[3] and finger_count == 3:
            return "INDEX_MIDDLE_RING"
        
        # All 5 fingers - open palm
        if finger_count == 5:
            return "PALM_OPEN"
        
        # Thumb + Index - volume control
        if fingers[0] and fingers[1] and finger_count == 2:
            return "THUMB_INDEX"
        
        # Thumbs up
        if fingers[0] and finger_count == 1 and not fingers[1]:
            return "THUMBS_UP"
        
        # Peace sign
        if fingers[1] and fingers[2] and not fingers[3] and not fingers[4]:
            return "PEACE"
        
        # Fist
        if finger_count == 0:
            return "FIST"
        
        return "UNKNOWN"
    
    def detect_gesture_sequence(self, landmarks_history: List, handedness: str) -> str:
        """Detect dynamic gestures from landmark history (for future ML)"""
        # Placeholder for sequence-based gesture detection
        if len(landmarks_history) < 2:
            return "NONE"
        
        return "DYNAMIC"
    
    def get_index_tip_position(self, landmarks: List[Tuple[int, int, int]]) -> Tuple[int, int]:
        """Get index finger tip position for mouse movement"""
        if not landmarks or len(landmarks) < 8:
            return 0, 0
        return landmarks[8][1], landmarks[8][2]
    
    def get_scroll_direction(self, landmarks: List[Tuple[int, int, int]], prev_y: int) -> int:
        """Get scroll direction based on index finger movement"""
        if not landmarks:
            return 0
        
        current_y = landmarks[8][2]
        delta = prev_y - current_y
        return int(delta * 1.5)
    
    def get_volume_action(self, landmarks: List[Tuple[int, int, int]]) -> str:
        """Determine volume action based on thumb-index distance"""
        if not landmarks:
            return "NONE"
        
        dist = self.calculate_distance(landmarks[4][1:], landmarks[8][1:])
        
        up_threshold = self.config.get("volume_up_threshold", 70)
        down_threshold = self.config.get("volume_down_threshold", 40)
        
        if dist > up_threshold:
            return "VOLUME_UP"
        elif dist < down_threshold:
            return "VOLUME_DOWN"
        return "NONE"
