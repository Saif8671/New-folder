import pyautogui
import time
import numpy as np
from typing import Tuple, Optional

class ActionExecutor:
    def __init__(self, config: dict):
        self.config = config
        
        # PyAutoGUI settings
        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0
        
        # Screen size
        self.screen_width, self.screen_height = pyautogui.size()
        
        # Smoothing
        self.smoothing_factor = config.get("smoothing_factor", 0.2)
        self.prev_x, self.prev_y = 0, 0
        
        # Cooldowns
        self.click_cooldown = config.get("click_cooldown", 0.35)
        self.scroll_cooldown = config.get("scroll_cooldown", 0.2)
        self.volume_cooldown = config.get("volume_cooldown", 0.5)
        
        # Timing
        self.last_click_time = 0
        self.last_scroll_time = 0
        self.last_volume_time = 0
        
        # Scroll state
        self.prev_scroll_y = None
        
        # Sensitivity
        self.sensitivity = config.get("mouse_sensitivity", 1.0)
        
    def move_mouse(self, x_cam: int, y_cam: int, frame_width: int, frame_height: int) -> None:
        """Move mouse with smoothing"""
        x_scr = np.interp(x_cam, (0, frame_width), (0, self.screen_width))
        y_scr = np.interp(y_cam, (0, frame_height), (0, self.screen_height))
        
        x_scr = np.interp(x_scr, (0, self.screen_width), (0, self.screen_width))
        y_scr = np.interp(y_scr, (0, self.screen_height), (0, self.screen_height))
        
        curr_x = self.prev_x + (x_scr - self.prev_x) * self.smoothing_factor
        curr_y = self.prev_y + (y_scr - self.prev_y) * self.smoothing_factor
        
        pyautogui.moveTo(curr_x, curr_y)
        self.prev_x, self.prev_y = curr_x, curr_y
    
    def left_click(self) -> bool:
        """Perform left click if cooldown passed"""
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.click()
            self.last_click_time = now
            return True
        return False
    
    def right_click(self) -> bool:
        """Perform right click if cooldown passed"""
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.rightClick()
            self.last_click_time = now
            return True
        return False
    
    def double_click(self) -> bool:
        """Perform double click if cooldown passed"""
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.doubleClick()
            self.last_click_time = now
            return True
        return False
    
    def scroll(self, delta: int) -> bool:
        """Perform scroll if cooldown passed"""
        now = time.time()
        if now - self.last_scroll_time > self.scroll_cooldown:
            pyautogui.scroll(delta)
            self.last_scroll_time = now
            return True
        return False
    
    def volume_up(self) -> bool:
        """Volume up if cooldown passed"""
        now = time.time()
        if now - self.last_volume_time > self.volume_cooldown:
            pyautogui.press("volumeup")
            self.last_volume_time = now
            return True
        return False
    
    def volume_down(self) -> bool:
        """Volume down if cooldown passed"""
        now = time.time()
        if now - self.last_volume_time > self.volume_cooldown:
            pyautogui.press("volumedown")
            self.last_volume_time = now
            return True
        return False
    
    def handle_scroll_gesture(self, y_position: int) -> Optional[int]:
        """Handle continuous scroll based on hand position"""
        if self.prev_scroll_y is None:
            self.prev_scroll_y = y_position
            return None
        
        delta = self.prev_scroll_y - y_position
        self.prev_scroll_y = y_position
        
        scroll_sensitivity = self.config.get("scroll_sensitivity", 1.5)
        return int(delta * scroll_sensitivity)
    
    def reset_scroll_state(self) -> None:
        """Reset scroll state"""
        self.prev_scroll_y = None
    
    def is_action_available(self, action_type: str) -> bool:
        """Check if action is available (cooldown passed)"""
        now = time.time()
        
        if action_type == "click":
            return now - self.last_click_time > self.click_cooldown
        elif action_type == "scroll":
            return now - self.last_scroll_time > self.scroll_cooldown
        elif action_type == "volume":
            return now - self.last_volume_time > self.volume_cooldown
        
        return True
    
    def reset_position(self) -> None:
        """Reset mouse position smoothing"""
        self.prev_x, self.prev_y = 0, 0
