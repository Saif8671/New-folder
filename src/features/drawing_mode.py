import cv2
import numpy as np
from typing import List, Tuple, Optional

class DrawingMode:
    def __init__(self, canvas_width: int = 1280, canvas_height: int = 720):
        self.canvas_width = canvas_width
        self.canvas_height = canvas_height
        
        self.canvas = np.ones((canvas_height, canvas_width, 3), np.uint8) * 255
        
        self.drawing = False
        self.current_color = (0, 0, 0)
        self.brush_size = 3
        
        self.colors = {
            'black': (0, 0, 0),
            'red': (0, 0, 255),
            'green': (0, 255, 0),
            'blue': (255, 0, 0),
            'yellow': (0, 255, 255),
            'white': (255, 255, 255),
        }
        
        self.color_names = list(self.colors.keys())
        self.current_color_index = 0
        
        self.last_point = None
        
    def start_drawing(self, x: int, y: int):
        """Start drawing from current position"""
        self.drawing = True
        self.last_point = (x, y)
    
    def draw(self, x: int, y: int):
        """Draw line from last point to current position"""
        if not self.drawing or self.last_point is None:
            return
        
        cv2.line(self.canvas, self.last_point, (x, y), 
                self.current_color, self.brush_size)
        self.last_point = (x, y)
    
    def stop_drawing(self):
        """Stop drawing"""
        self.drawing = False
        self.last_point = None
    
    def set_color(self, color_name: str):
        """Set current drawing color"""
        if color_name in self.colors:
            self.current_color = self.colors[color_name]
    
    def next_color(self):
        """Cycle to next color"""
        self.current_color_index = (self.current_color_index + 1) % len(self.color_names)
        self.current_color = self.colors[self.color_names[self.current_color_index]]
    
    def set_brush_size(self, size: int):
        """Set brush size"""
        self.brush_size = max(1, min(20, size))
    
    def increase_brush(self):
        """Increase brush size"""
        self.brush_size = min(20, self.brush_size + 1)
    
    def decrease_brush(self):
        """Decrease brush size"""
        self.brush_size = max(1, self.brush_size - 1)
    
    def clear_canvas(self):
        """Clear the canvas"""
        self.canvas = np.ones((self.canvas_height, self.canvas_width, 3), np.uint8) * 255
    
    def undo(self):
        """Undo last stroke (simplified - just clear for now)"""
        self.clear_canvas()
    
    def save_canvas(self, filename: str = "drawing.png"):
        """Save canvas to file"""
        cv2.imwrite(filename, self.canvas)
        return filename
    
    def get_canvas_for_display(self, frame_shape: Tuple) -> np.ndarray:
        """Resize canvas to fit in display frame"""
        canvas_copy = self.canvas.copy()
        
        target_h, target_w = frame_shape[:2]
        
        if target_w < self.canvas_width:
            scale = target_w / self.canvas_width
            new_w = int(self.canvas_width * scale)
            new_h = int(self.canvas_height * scale)
            canvas_copy = cv2.resize(canvas_copy, (new_w, new_h))
        
        return canvas_copy
    
    def draw_ui(self, frame: np.ndarray) -> np.ndarray:
        """Draw drawing mode UI on frame"""
        h, w, _ = frame.shape
        
        ui_height = 80
        ui_area = np.zeros((ui_height, w, 3), dtype=np.uint8)
        ui_area[:] = (40, 40, 40)
        
        color_x = 20
        for i, (name, color) in enumerate(self.colors.items()):
            is_selected = self.color_names[self.current_color_index] == name
            radius = 15 if is_selected else 12
            cv2.circle(ui_area, (color_x + i * 50, 40), radius, color, -1)
            if is_selected:
                cv2.circle(ui_area, (color_x + i * 50, 40), radius, (255, 255, 255), 2)
        
        brush_text = f"Brush: {self.brush_size}"
        cv2.putText(ui_area, brush_text, (w - 200, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        help_text = "Mode: DRAWING | Color: [C] | Brush: [+/-] | Clear: [X] | Save: [S]"
        cv2.putText(ui_area, help_text, (10, 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 180, 180), 1)
        
        result = np.vstack([ui_area, frame])
        
        return result
    
    def handle_key(self, key: int):
        """Handle keyboard input"""
        if key == ord('c'):
            self.next_color()
        elif key == ord('+') or key == ord('='):
            self.increase_brush()
        elif key == ord('-'):
            self.decrease_brush()
        elif key == ord('x'):
            self.clear_canvas()
        elif key == ord('s'):
            self.save_canvas()
            return "SAVED"
        return None


class AirCanvas:
    def __init__(self):
        self.drawing_mode = DrawingMode()
        self.enabled = False
        self.overlay_canvas = None
        
    def toggle(self):
        """Toggle drawing mode"""
        self.enabled = not self.enabled
        if self.enabled:
            self.drawing_mode.clear_canvas()
        return self.enabled
    
    def process_index_finger(self, x: int, y: int, fingers_up: List[bool]):
        """Process index finger for drawing"""
        if not self.enabled:
            return
        
        if fingers_up and fingers_up[1] and sum(fingers_up) == 1:
            if not self.drawing_mode.drawing or self.drawing_mode.last_point is None:
                self.drawing_mode.start_drawing(x, y)
            self.drawing_mode.draw(x, y)
        else:
            self.drawing_mode.stop_drawing()
    
    def reset(self):
        """Reset drawing mode"""
        self.drawing_mode.stop_drawing()
        self.drawing_mode.clear_canvas()
