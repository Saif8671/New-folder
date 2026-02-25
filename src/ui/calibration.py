import cv2
import mediapipe as mp
import numpy as np

class CalibrationWizard:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        self.cap = cv2.VideoCapture(0)
        
        self.calibration_steps = [
            {"name": "Open Palm", "description": "Show your open palm to the camera", "target": "PALM_OPEN"},
            {"name": "Fist", "description": "Make a fist with your hand", "target": "FIST"},
            {"name": "Point Index", "description": "Point with your index finger only", "target": "INDEX_ONLY"},
            {"name": "Peace Sign", "description": "Show peace sign (index + middle)", "target": "PEACE"},
            {"name": "Thumbs Up", "description": "Show thumbs up gesture", "target": "THUMBS_UP"},
        ]
        
        self.current_step = 0
        self.calibration_data = {}
        
    def run_calibration(self):
        """Run full calibration wizard"""
        print("\n=== Hand Gesture Calibration ===")
        print("Follow the on-screen instructions for each gesture.\n")
        
        for i, step in enumerate(self.calibration_steps):
            self.current_step = i
            self.calibrate_gesture(step)
        
        self.save_calibration()
        print("\n=== Calibration Complete! ===")
        
        self.cap.release()
        self.hands.close()
        cv2.destroyAllWindows()
        
        return self.calibration_data
    
    def calibrate_gesture(self, step: dict):
        """Calibrate a single gesture"""
        gesture_name = step["name"]
        target = step["target"]
        
        frames_captured = 0
        required_frames = 30
        gesture_frames = []
        
        print(f"Calibrating: {gesture_name}")
        
        while frames_captured < required_frames:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = self.hands.process(rgb)
            
            display = frame.copy()
            
            progress = frames_captured / required_frames
            
            cv2.rectangle(display, (50, 200), (50 + int(600 * progress), 230), (0, 255, 0), -1)
            cv2.rectangle(display, (50, 200), (650, 230), (255, 255, 255), 2)
            
            cv2.putText(display, f"Gesture: {gesture_name}", (50, 150),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
            cv2.putText(display, step["description"], (50, 180),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
            
            cv2.putText(display, f"Progress: {int(progress * 100)}%", (50, 270),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            
            cv2.putText(display, "Press SPACE to skip", (450, 270),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (150, 150, 150), 1)
            
            if result.multi_hand_landmarks:
                for hl in result.multi_hand_landmarks:
                    self.mp_draw.draw_landmarks(display, hl, self.mp_hands.HAND_CONNECTIONS)
                    
                    landmarks = []
                    for lm in hl.landmark:
                        landmarks.append([lm.x, lm.y, lm.z])
                    gesture_frames.append(landmarks)
                    frames_captured += 1
            
            cv2.imshow("Calibration", display)
            
            if cv2.waitKey(1) & 0xFF == ord(' '):
                break
        
        if gesture_frames:
            self.calibration_data[target] = {
                "frames": gesture_frames,
                "count": len(gesture_frames)
            }
            print(f"  Captured {len(gesture_frames)} frames")
    
    def save_calibration(self):
        """Save calibration data"""
        import json
        import os
        
        os.makedirs("config", exist_ok=True)
        
        simplified_data = {}
        for gesture, data in self.calibration_data.items():
            if "frames" in data and data["frames"]:
                avg_landmarks = np.mean(data["frames"], axis=0)
                simplified_data[gesture] = avg_landmarks.tolist()
        
        with open("config/calibration.json", "w") as f:
            json.dump(simplified_data, f)
        
        print("Calibration saved to config/calibration.json")

def main():
    wizard = CalibrationWizard()
    wizard.run_calibration()

if __name__ == "__main__":
    main()
