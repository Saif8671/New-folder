import cv2
import time
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.core.hand_detector import HandDetector
from src.core.gesture_classifier import GestureClassifier
from src.core.action_executor import ActionExecutor
from src.core.config_manager import ConfigManager
from src.ui.overlay import GestureOverlay
from src.features.drawing_mode import AirCanvas
from src.features.presentation_mode import PresentationMode
from src.features.gaming_mode import GamingMode
from src.features.system_controls import SystemControls, MediaControls

class HandGestureController:
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'settings.yaml')
        
        self.config_manager = ConfigManager(config_path)
        self.config = self.config_manager.get_all()
        
        self.hand_detector = HandDetector(self.config)
        self.gesture_classifier = GestureClassifier(self.config)
        self.action_executor = ActionExecutor(self.config)
        
        self.overlay = GestureOverlay()
        
        self.air_canvas = AirCanvas()
        self.presentation_mode = PresentationMode()
        self.gaming_mode = GamingMode()
        self.system_controls = SystemControls()
        self.media_controls = MediaControls()
        
        self.current_mode = "normal"
        self.mode_shortcuts = {
            'd': 'drawing',
            'p': 'presentation', 
            'g': 'gaming',
            'n': 'normal',
        }
        
        self.running = False
        self.fps = 0
        self.frame_count = 0
        self.start_time = time.time()
        
    def start(self) -> None:
        print("=" * 50)
        print("  HAND GESTURE CONTROLLER")
        print("=" * 50)
        print("\nModes: [D] Drawing | [P] Presentation | [G] Gaming | [N] Normal")
        print("Press ESC to exit\n")
        
        if not self.hand_detector.open_camera():
            print("Error: Could not open camera")
            return
        
        self.running = True
        print("Camera opened successfully\n")
        
        self.main_loop()
    
    def main_loop(self) -> None:
        while self.running:
            frame = self.hand_detector.read_frame()
            if frame is None:
                break
            
            frame_height, frame_width, _ = frame.shape
            
            key = cv2.waitKey(1) & 0xFF
            if key == 27:
                self.running = False
            elif chr(key) in self.mode_shortcuts:
                self.switch_mode(self.mode_shortcuts[chr(key)])
            
            if self.current_mode == "drawing":
                frame = self.handle_drawing_mode(frame, frame_width, frame_height)
            else:
                frame = self.handle_normal_mode(frame, frame_width, frame_height)
            
            self.frame_count += 1
            elapsed = time.time() - self.start_time
            if elapsed > 0:
                self.fps = self.frame_count / elapsed
            
            cv2.putText(frame, f"Mode: {self.current_mode.upper()}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(frame, f"FPS: {self.fps:.1f}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            window_title = self.config.get("window_title", "Hand Gesture Controller")
            cv2.imshow(window_title, frame)
        
        self.cleanup()
    
    def switch_mode(self, mode: str):
        self.current_mode = mode
        
        if mode == "drawing":
            self.air_canvas.toggle()
        elif mode == "presentation":
            self.presentation_mode.toggle()
        elif mode == "gaming":
            self.gaming_mode.toggle()
        elif mode == "normal":
            self.air_canvas.enabled = False
            self.presentation_mode.enabled = False
            self.gaming_mode.enabled = False
        
        print(f"Switched to {mode.upper()} mode")
    
    def handle_normal_mode(self, frame, frame_width, frame_height):
        gesture_text = "Idle"
        
        multi_landmarks, multi_handedness = self.hand_detector.process_hands(frame)
        
        if multi_landmarks and multi_handedness:
            for hand_lm, handedness in zip(multi_landmarks, multi_handedness):
                label = handedness.classification[0].label
                landmarks = self.hand_detector.get_landmarks_list(hand_lm)
                gesture = self.gesture_classifier.classify_gesture(landmarks, label)
                
                action = self.execute_gesture(label, gesture, landmarks, frame_width, frame_height)
                
                if action:
                    gesture_text = action
                
                frame = self.hand_detector.draw_landmarks(frame, hand_lm)
                
                if self.config.get("overlay_enabled", True):
                    frame = self.overlay.draw_overlay(frame, gesture, label, fps=self.fps)
        
        cv2.putText(frame, f"Gesture: {gesture_text}", (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return frame
    
    def handle_drawing_mode(self, frame, frame_width, frame_height):
        gesture_text = "Drawing Mode"
        
        multi_landmarks, multi_handedness = self.hand_detector.process_hands(frame)
        
        if multi_landmarks and multi_handedness:
            for hand_lm, handedness in zip(multi_landmarks, multi_handedness):
                label = handedness.classification[0].label
                landmarks = self.hand_detector.get_landmarks_list(hand_lm)
                gesture = self.gesture_classifier.classify_gesture(landmarks, label)
                fingers = self.gesture_classifier.get_fingers_up(landmarks, label)
                
                if label == "Right":
                    x, y = landmarks[8][1], landmarks[8][2]
                    self.air_canvas.process_index_finger(x, y, fingers)
                    
                    if gesture == "INDEX_ONLY":
                        gesture_text = "Drawing..."
                
                frame = self.hand_detector.draw_landmarks(frame, hand_lm)
        
        canvas = self.air_canvas.drawing_mode.get_canvas_for_display(frame.shape)
        
        h, w = frame.shape[:2]
        canvas_h, canvas_w = canvas.shape[:2]
        
        if canvas_w < w:
            x_offset = (w - canvas_w) // 2
            frame[:canvas_h, x_offset:x_offset+canvas_w] = canvas
        
        frame = self.air_canvas.drawing_mode.draw_ui(frame)
        
        return frame
    
    def execute_gesture(self, hand: str, gesture: str, landmarks: list, frame_width: int, frame_height: int) -> str:
        action = "NONE"
        
        if hand == "Right":
            if gesture == "INDEX_ONLY":
                x, y = self.gesture_classifier.get_index_tip_position(landmarks)
                self.action_executor.move_mouse(x, y, frame_width, frame_height)
                action = "Move"
            
            elif gesture == "INDEX_MIDDLE":
                if self.action_executor.left_click():
                    action = "Left Click"
            
            elif gesture == "INDEX_MIDDLE_RING":
                if self.action_executor.right_click():
                    action = "Right Click"
        
        elif hand == "Left":
            if gesture == "PALM_OPEN":
                y = landmarks[8][2]
                delta = self.action_executor.handle_scroll_gesture(y)
                if delta and abs(delta) > 5:
                    self.action_executor.scroll(delta)
                    action = "Scroll"
            
            elif gesture == "THUMB_INDEX":
                volume_action = self.gesture_classifier.get_volume_action(landmarks)
                if volume_action == "VOLUME_UP":
                    if self.action_executor.volume_up():
                        action = "Volume Up"
                elif volume_action == "VOLUME_DOWN":
                    if self.action_executor.volume_down():
                        action = "Volume Down"
            
            else:
                self.action_executor.reset_scroll_state()
        
        return action
    
    def cleanup(self) -> None:
        print("\nCleaning up...")
        self.hand_detector.close()
        cv2.destroyAllWindows()
        print("Hand Gesture Controller stopped")

def main():
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'settings.yaml')
    controller = HandGestureController(config_path)
    controller.start()

if __name__ == "__main__":
    main()
