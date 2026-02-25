import pyautogui
import time
from typing import Optional

class PresentationMode:
    def __init__(self):
        self.enabled = False
        
        self.last_action_time = 0
        self.action_cooldown = 0.5
        
        self.swipe_threshold = 100
        self.swipe_history = []
        self.history_length = 10
        
        self.laser_pointer_enabled = False
        self.laser_position = None
        
    def toggle(self):
        """Toggle presentation mode"""
        self.enabled = not self.enabled
        if self.enabled:
            print("Presentation Mode: ON")
            print("Controls: Swipe L/R=Navigate | Index=Laser | Point=Highlight")
        else:
            print("Presentation Mode: OFF")
            self.laser_pointer_enabled = False
        return self.enabled
    
    def next_slide(self) -> bool:
        """Go to next slide"""
        now = time.time()
        if now - self.last_action_time > self.action_cooldown:
            try:
                pyautogui.press('right')
                self.last_action_time = now
                return True
            except:
                pass
        return False
    
    def previous_slide(self) -> bool:
        """Go to previous slide"""
        now = time.time()
        if now - self.last_action_time > self.action_cooldown:
            try:
                pyautogui.press('left')
                self.last_action_time = now
                return True
            except:
                pass
        return False
    
    def start_presentation(self) -> bool:
        """Start presentation (F5)"""
        try:
            pyautogui.press('f5')
            return True
        except:
            return False
    
    def end_presentation(self) -> bool:
        """End presentation (Esc)"""
        try:
            pyautogui.press('esc')
            return True
        except:
            return False
    
    def toggle_laser(self):
        """Toggle laser pointer"""
        self.laser_pointer_enabled = not self.laser_pointer_enabled
        return self.laser_pointer_enabled
    
    def update_swipe_history(self, x: int, y: int):
        """Update swipe detection history"""
        self.swipe_history.append((x, y, time.time()))
        
        if len(self.swipe_history) > self.history_length:
            self.swipe_history.pop(0)
    
    def detect_swipe(self) -> Optional[str]:
        """Detect swipe gesture from history"""
        if len(self.swipe_history) < 5:
            return None
        
        start = self.swipe_history[0]
        end = self.swipe_history[-1]
        
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        dt = end[2] - start[2]
        
        if dt < 1.0:
            if abs(dx) > self.swipe_threshold and abs(dx) > abs(dy) * 2:
                if dx > 0:
                    return "SWIPE_RIGHT"
                else:
                    return "SWIPE_LEFT"
            
            if abs(dy) > self.swipe_threshold and abs(dy) > abs(dx) * 2:
                if dy > 0:
                    return "SWIPE_DOWN"
                else:
                    return "SWIPE_UP"
        
        return None
    
    def handle_swipe(self, swipe_direction: str) -> str:
        """Handle detected swipe"""
        if swipe_direction == "SWIPE_RIGHT":
            if self.next_slide():
                return "Next Slide"
        elif swipe_direction == "SWIPE_LEFT":
            if self.previous_slide():
                return "Previous Slide"
        elif swipe_direction == "SWIPE_UP":
            if self.start_presentation():
                return "Start Presentation"
        elif swipe_direction == "SWIPE_DOWN":
            if self.end_presentation():
                return "End Presentation"
        
        return "NONE"
    
    def process_gesture(self, gesture: str, landmarks: list = None) -> str:
        """Process gesture for presentation control"""
        if not self.enabled:
            return "NONE"
        
        if gesture == "INDEX_ONLY":
            self.update_swipe_history(landmarks[8][1], landmarks[8][2])
            swipe = self.detect_swipe()
            if swipe:
                self.swipe_history = []
                return self.handle_swipe(swipe)
            return "Laser Move"
        
        elif gesture == "PALM_OPEN":
            self.swipe_history = []
            return "Highlight Mode"
        
        elif gesture == "THUMBS_UP":
            self.swipe_history = []
            if self.toggle_laser():
                return "Laser On"
            return "Laser Off"
        
        elif gesture == "FIST":
            self.swipe_history = []
            return "Pointer"
        
        self.swipe_history = []
        return "NONE"
    
    def draw_laser(self, frame, x: int, y: int, color=(0, 0, 255)):
        """Draw laser pointer on frame"""
        if not self.laser_pointer_enabled or frame is None:
            return frame
        
        cv2 = self._get_cv2()
        if cv2 is None:
            return frame
        
        cv2.circle(frame, (x, y), 10, color, -1)
        cv2.circle(frame, (x, y), 15, (255, 255, 255), 2)
        
        return frame
    
    def _get_cv2(self):
        """Get cv2 module (lazy import)"""
        try:
            import cv2
            return cv2
        except:
            return None
    
    def reset(self):
        """Reset presentation mode state"""
        self.swipe_history = []
        self.laser_pointer_enabled = False
