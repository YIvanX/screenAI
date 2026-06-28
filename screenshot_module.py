# screenshot_module.py
import os
from datetime import datetime
import pyautogui

def take_screenshot():
    os.makedirs("captures", exist_ok=True)
    filename = datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")
    path = os.path.join("captures", filename)

    img = pyautogui.screenshot()
    img.save(path)

    return path