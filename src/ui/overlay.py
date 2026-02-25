import cv2
import numpy as np
from typing import List, Tuple, Optional

class GestureOverlay:
    def __init__(self, width: int = 1920, height: int = 1080):
        self.width = width
        self.height = height
        
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.font_scale = 0.8
        self.font_thickness = 2
        
        self.gesture_history = []
        self.max_history = 5
        
    def draw_overlay(self, frame: np.ndarray, gesture: str, hand_side: str, 
                    confidence: float = 1.0, fps: float = 0) -> np.ndarray:
        """Draw gesture overlay on frame"""
        if frame is None:
            return frame
        
        h, w, _ = frame.shape
        
        overlay = frame.copy()
        
        self.add_gesture_to_history(gesture, hand_side)
        
        self.draw_hand_info(overlay, gesture, hand_side, confidence, 10, h - 100)
        
        self.draw_gesture_history(overlay, 10, 60)
        
        self.draw_fps(overlay, fps, w - 100, 30)
        
        alpha = 0.7
        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        return frame
    
    def add_gesture_to_history(self, gesture: str, hand_side: str):
        """Add gesture to history"""
        if gesture and gesture != "NONE" and gesture != "Idle":
            entry = f"{hand_side}: {gesture}"
            if entry not in self.gesture_history:
                self.gesture_history.insert(0, entry)
                if len(self.gesture_history) > self.max_history:
                    self.gesture_history.pop()
    
    def draw_hand_info(self, frame: np.ndarray, gesture: str, hand_side: str, 
                      confidence: float, x: int, y: int):
        """Draw current hand information"""
        color = (0, 255, 0) if hand_side == "Right" else (255, 0, 0)
        
        cv2.rectangle(frame, (x - 5, y - 35), (x + 250, y + 10), color, -1)
        
        text = f"{hand_side}: {gesture}"
        cv2.putText(frame, text, (x, y), self.font, 0.7, (255, 255, 255), 2)
        
        conf_text = f"Conf: {confidence:.2f}"
        cv2.putText(frame, conf_text, (x, y - 20), self.font, 0.5, (200, 200, 200), 1)
    
    def draw_gesture_history(self, frame: np.ndarray, x: int, y: int):
        """Draw gesture history"""
        cv2.putText(frame, "Recent Actions:", (x, y), self.font, 0.6, (150, 150, 150), 1)
        
        for i, action in enumerate(self.gesture_history):
            y_pos = y + 25 + (i * 22)
            cv2.putText(frame, f"• {action}", (x, y_pos), self.font, 0.5, (200, 200, 200), 1)
    
    def draw_fps(self, frame: np.ndarray, fps: float, x: int, y: int):
        """Draw FPS counter"""
        cv2.putText(frame, f"FPS: {fps:.1f}", (x, y), self.font, 0.6, (0, 255, 0), 2)
    
    def draw_hand_skeleton(self, frame: np.ndarray, landmarks: List[Tuple[int, int]], 
                          connections: List[Tuple[int, int]], color: Tuple = (0, 255, 0)):
        """Draw hand skeleton with connections"""
        if not landmarks:
            return frame
        
        for point in landmarks:
            cv2.circle(frame, (point[0], point[1]), 5, color, -1)
        
        for connection in connections:
            if connection[0] < len(landmarks) and connection[1] < len(landmarks):
                pt1 = (landmarks[connection[0]][0], landmarks[connection[0]][1])
                pt2 = (landmarks[connection[1]][0], landmarks[connection[1]][1])
                cv2.line(frame, pt1, pt2, color, 2)
        
        return frame
    
    def draw_gesture_guide(self, frame: np.ndarray, gesture: str, x: int, y: int):
        """Draw gesture guide/help"""
        guide_text = [
            "Right Hand:",
            "  - Index: Move mouse",
            "  - Index+Middle: Left click",
            "  - Index+Middle+Ring: Right click",
            "Left Hand:",
            "  - Open palm: Scroll",
            "  - Thumb+Index: Volume"
        ]
        
        cv2.rectangle(frame, (x - 10, y - 20), (x + 280, y + 150), (0, 0, 0), -1)
        
        for i, line in enumerate(guide_text):
            y_pos = y + (i * 18)
            cv2.putText(frame, line, (x, y_pos), self.font, 0.4, (180, 180, 180), 1)
    
    def clear_history(self):
        """Clear gesture history"""
        self.gesture_history = []

class TransparentOverlay:
    def __init__(self):
        self.visible = False
        
    def create_transparent_window(self, width: int, height: int):
        """Create transparent overlay window (platform specific)"""
        pass
    
    def toggle(self):
        """Toggle overlay visibility"""
        self.visible = not self.visible
        return self.visible
