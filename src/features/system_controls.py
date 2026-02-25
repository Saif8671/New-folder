import time
from typing import Optional
import platform

class SystemControls:
    def __init__(self):
        self.last_action_time = 0
        self.action_cooldown = 0.3
        
        self.brightness_step = 10
        self.brightness = 50
        
    def get_system(self) -> str:
        """Get current operating system"""
        return platform.system()
    
    def _can_perform_action(self) -> bool:
        """Check if action can be performed (cooldown)"""
        now = time.time()
        if now - self.last_action_time > self.action_cooldown:
            self.last_action_time = now
            return True
        return False
    
    def volume_up(self) -> bool:
        """Increase system volume"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.press("volumeup")
            return True
        except:
            return False
    
    def volume_down(self) -> bool:
        """Decrease system volume"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.press("volumedown")
            return True
        except:
            return False
    
    def mute_volume(self) -> bool:
        """Mute/unmute system volume"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.press("volumemute")
            return True
        except:
            return False
    
    def increase_brightness(self) -> bool:
        """Increase screen brightness"""
        if not self._can_perform_action():
            return False
        
        system = self.get_system()
        
        if system == "Windows":
            try:
                import subprocess
                self.brightness = min(100, self.brightness + self.brightness_step)
                command = f'powershell -Command "(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{self.brightness})"'
                subprocess.run(command, shell=True, capture_output=True)
                return True
            except:
                pass
        
        return False
    
    def decrease_brightness(self) -> bool:
        """Decrease screen brightness"""
        if not self._can_perform_action():
            return False
        
        system = self.get_system()
        
        if system == "Windows":
            try:
                import subprocess
                self.brightness = max(0, self.brightness - self.brightness_step)
                command = f'powershell -Command "(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{self.brightness})"'
                subprocess.run(command, shell=True, capture_output=True)
                return True
            except:
                pass
        
        return False
    
    def take_screenshot(self, filename: str = None) -> Optional[str]:
        """Take screenshot"""
        if not self._can_perform_action():
            return None
        
        try:
            import pyautogui
            if filename is None:
                import datetime
                filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            pyautogui.screenshot(filename)
            return filename
        except:
            return None
    
    def minimize_window(self) -> bool:
        """Minimize current window"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'down')
            return True
        except:
            return False
    
    def maximize_window(self) -> bool:
        """Maximize current window"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'up')
            return True
        except:
            return False
    
    def close_window(self) -> bool:
        """Close current window"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('alt', 'f4')
            return True
        except:
            return False
    
    def switch_window(self) -> bool:
        """Switch to next window (Alt+Tab)"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('alt', 'tab')
            return True
        except:
            return False
    
    def new_virtual_desktop(self) -> bool:
        """Create new virtual desktop (Windows 10+)"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'ctrl', 'd')
            return True
        except:
            return False
    
    def next_virtual_desktop(self) -> bool:
        """Switch to next virtual desktop"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'ctrl', 'right')
            return True
        except:
            return False
    
    def prev_virtual_desktop(self) -> bool:
        """Switch to previous virtual desktop"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'ctrl', 'left')
            return True
        except:
            return False
    
    def open_task_view(self) -> bool:
        """Open Windows Task View"""
        if not self._can_perform_action():
            return False
        
        try:
            import pyautogui
            pyautogui.hotkey('win', 'tab')
            return True
        except:
            return False
    
    def process_gesture(self, gesture: str, handedness: str = "Left") -> str:
        """Process gesture for system control"""
        return "NONE"


class MediaControls:
    def __init__(self):
        self.last_action_time = 0
        self.action_cooldown = 0.5
    
    def _can_perform(self) -> bool:
        now = time.time()
        if now - self.last_action_time > self.action_cooldown:
            self.last_action_time = now
            return True
        return False
    
    def play_pause(self) -> bool:
        """Play/Pause media"""
        if not self._can_perform():
            return False
        try:
            import pyautogui
            pyautogui.press('playpause')
            return True
        except:
            return False
    
    def next_track(self) -> bool:
        """Next track"""
        if not self._can_perform():
            return False
        try:
            import pyautogui
            pyautogui.press('nexttrack')
            return True
        except:
            return False
    
    def prev_track(self) -> bool:
        """Previous track"""
        if not self._can_perform():
            return False
        try:
            import pyautogui
            pyautogui.press('prevtrack')
            return True
        except:
            return False
