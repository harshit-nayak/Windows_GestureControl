import json
import keyboard
from core.mouse_engine import MouseEngine

class ActionExecutor:
    def __init__(self):
        with open("config/mappings.json") as f:
            self.mappings = json.load(f)

        self.mouse = MouseEngine()

    def execute(self, mode, gesture):
        if gesture not in self.mappings[mode]:
            return

        action = self.mappings[mode][gesture]

        if action.startswith("key:"):
            key = action.split(":")[1]
            keyboard.press_and_release(key)

        elif action == "mouse_click":
            self.mouse.click()
