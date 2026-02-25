import cv2
import mediapipe as mp
import numpy as np
from typing import List, Tuple, Optional

class HandDetector:
    def __init__(self, config: dict):
        self.config = config
        
        # MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=config.get("max_num_hands", 2),
            min_detection_confidence=config.get("min_detection_confidence", 0.75),
            min_tracking_confidence=config.get("min_tracking_confidence", 0.75)
        )
        
        # MediaPipe Drawing
        self.mp_draw = mp.solutions.drawing_utils
        self.hand_connections = self.mp_hands.HAND_CONNECTIONS
        
        # Camera
        self.cap = cv2.VideoCapture(config.get("camera_id", 0))
        
        # Frame info
        self.frame_width = 0
        self.frame_height = 0
        
        # Debug
        self.debug_mode = config.get("debug_mode", False)
        
    def open_camera(self) -> bool:
        """Open camera and return success status"""
        if not self.cap.isOpened():
            self.cap.open(self.config.get("camera_id", 0))
        
        success, frame = self.cap.read()
        if success:
            self.frame_height, self.frame_width, _ = frame.shape
            return True
        return False
    
    def read_frame(self) -> Optional[np.ndarray]:
        """Read frame from camera and return it"""
        success, frame = self.cap.read()
        if not success:
            return None
        
        # Flip for mirror view
        frame = cv2.flip(frame, 1)
        return frame
    
    def process_hands(self, frame: np.ndarray) -> Tuple[Optional[List], Optional[List]]:
        """Process frame and return hand landmarks and handedness"""
        if frame is None:
            return None, None
        
        # Convert to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process hands
        result = self.hands.process(rgb_frame)
        
        if result.multi_hand_landmarks and result.multi_handedness:
            return result.multi_hand_landmarks, result.multi_handedness
        return None, None
    
    def get_landmarks_list(self, hand_landmarks) -> List[Tuple[int, int, int]]:
        """Convert hand landmarks to list of (id, x, y)"""
        if hand_landmarks is None:
            return []
        
        landmarks = []
        for id, lm in enumerate(hand_landmarks.landmark):
            x = int(lm.x * self.frame_width)
            y = int(lm.y * self.frame_height)
            landmarks.append((id, x, y))
        
        return landmarks
    
    def draw_landmarks(self, frame: np.ndarray, hand_landmarks):
        """Draw hand landmarks on frame"""
        if hand_landmarks is None:
            return frame
        
        if self.config.get("landmark_display", True):
            self.mp_draw.draw_landmarks(frame, hand_landmarks, self.hand_connections)
        
        return frame
    
    def close(self):
        """Release camera and MediaPipe resources"""
        self.hands.close()
        self.cap.release()