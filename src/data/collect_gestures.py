import cv2
import mediapipe as mp
import numpy as np
import csv
import os
import time
from datetime import datetime

class GestureDataCollector:
    def __init__(self, output_dir: str = "data/gestures"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        self.cap = cv2.VideoCapture(0)
        self.recording = False
        self.sequence = []
        self.gesture_name = ""
        
    def get_landmarks_array(self, hand_landmarks, width: int, height: int) -> np.ndarray:
        """Extract landmarks as flattened array"""
        landmarks = []
        for lm in hand_landmarks.landmark:
            landmarks.extend([lm.x, lm.y, lm.z])
        return np.array(landmarks)
    
    def start_recording(self, gesture_name: str, sequence_length: int = 30):
        """Start recording a gesture sequence"""
        self.gesture_name = gesture_name
        self.sequence_length = sequence_length
        self.sequence = []
        self.recording = True
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.filename = os.path.join(self.output_dir, f"{gesture_name}_{timestamp}.csv")
        
    def record_frame(self, hand_landmarks, width: int, height: int) -> bool:
        """Record a single frame to the sequence"""
        if not self.recording:
            return False
            
        landmarks = self.get_landmarks_array(hand_landmarks, width, height)
        self.sequence.append(landmarks)
        
        if len(self.sequence) >= self.sequence_length:
            self.save_sequence()
            return True
        return False
    
    def save_sequence(self):
        """Save recorded sequence to CSV"""
        if not self.sequence:
            return
            
        with open(self.filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([f"gesture:{self.gesture_name}"] + [f"frame_{i}" for i in range(len(self.sequence[0]))])
            
            for i, frame_data in enumerate(self.sequence):
                writer.writerow([f"{self.gesture_name}_{i}"] + list(frame_data))
        
        print(f"Saved: {self.filename} ({len(self.sequence)} frames)")
        self.recording = False
        self.sequence = []
    
    def stop_recording(self):
        """Stop recording without saving"""
        self.recording = False
        self.sequence = []
    
    def collect_interactive(self):
        """Interactive data collection mode"""
        gestures = [
            "swipe_left", "swipe_right", "swipe_up", "swipe_down",
            "pinch", "zoom_in", "zoom_out",
            "rotate_cw", "rotate_ccw",
            "point_up", "point_down"
        ]
        
        current_gesture = 0
        frame_count = 0
        recording_state = "ready"
        
        print(f"\n=== Gesture Data Collection ===")
        print(f"Current gesture: {gestures[current_gesture]}")
        print("Controls:")
        print("  SPACE - Start/Stop recording")
        print("  N     - Next gesture")
        print("  P     - Previous gesture")
        print("  Q     - Quit")
        print("================================\n")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = self.hands.process(rgb)
            
            display_frame = frame.copy()
            
            if result.multi_hand_landmarks:
                for hl in result.multi_hand_landmarks:
                    self.mp_draw.draw_landmarks(display_frame, hl, self.mp_hands.HAND_CONNECTIONS)
                    
                    if recording_state == "recording":
                        self.record_frame(hl, w, h)
            
            progress = len(self.sequence) / 30 * 100 if recording_state == "recording" else 0
            
            status_color = (0, 255, 0) if recording_state == "ready" else (0, 0, 255)
            cv2.putText(display_frame, f"Gesture: {gestures[current_gesture]}", (10, 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(display_frame, f"State: {recording_state.upper()}", (10, 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
            cv2.putText(display_frame, f"Progress: {progress:.0f}%", (10, 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            
            cv2.imshow("Gesture Data Collection", display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                break
            elif key == ord(' '):
                if recording_state == "ready":
                    recording_state = "recording"
                    self.start_recording(gestures[current_gesture])
                else:
                    self.stop_recording()
                    recording_state = "ready"
            elif key == ord('n'):
                current_gesture = (current_gesture + 1) % len(gestures)
                recording_state = "ready"
            elif key == ord('p'):
                current_gesture = (current_gesture - 1) % len(gestures)
                recording_state = "ready"
        
        self.cap.release()
        self.hands.close()
        cv2.destroyAllWindows()

def main():
    collector = GestureDataCollector()
    collector.collect_interactive()

if __name__ == "__main__":
    main()
