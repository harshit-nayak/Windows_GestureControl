import pyautogui

class MouseEngine:
    def move(self, x, y):
        screen_w, screen_h = pyautogui.size()
        pyautogui.moveTo(int(x * screen_w), int(y * screen_h))

    def click(self):
        pyautogui.click()
