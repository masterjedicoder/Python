import pyautogui
import time

pyautogui.moveTo(100, 500, duration=1)

time.sleep(2) # 2 seconds

pyautogui.moveTo(500, None, duration=1.5) # Uses the same Y as before
