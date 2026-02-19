import json
import os
from core.window_detector import get_active_process

CONFIG_PATH = os.path.join("config", "gestures.json")

def load_gestures():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def get_action_for_gesture(gesture):
    gestures = load_gestures()
    active_app = get_active_process()

    for g in gestures:
        if g["name"] == gesture and g["enabled"]:
            if active_app in g.get("app_specific", {}):
                return g["app_specific"][active_app]
            return g["global_action"]

    return None
