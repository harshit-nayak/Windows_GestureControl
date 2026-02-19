import os
import json

CONFIG_PATH = "config/gestures.json"
DATASET_PATH = "dataset"


def load_gestures():
    if not os.path.exists(CONFIG_PATH):
        return []

    try:
        with open(CONFIG_PATH, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except json.JSONDecodeError:
        return []


def save_gestures(gestures):
    os.makedirs("config", exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump(gestures, f, indent=4)


def add_gesture(name, action):
    gestures = load_gestures()

    # prevent duplicates
    if any(g["name"] == name for g in gestures):
        raise ValueError("Gesture already exists")

    gestures.append({
        "name": name,
        "action": action
    })

    os.makedirs(os.path.join(DATASET_PATH, name), exist_ok=True)
    save_gestures(gestures)


def delete_gesture(name):
    gestures = load_gestures()
    gestures = [g for g in gestures if g["name"] != name]
    save_gestures(gestures)


def update_action(name, action):
    gestures = load_gestures()

    for g in gestures:
        if g["name"] == name:
            g["action"] = action

    save_gestures(gestures)
