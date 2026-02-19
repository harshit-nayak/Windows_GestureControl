import cv2
import numpy as np
import torch
import pyautogui
import os
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from services.gesture_service import load_gestures
from ann.train import GestureANN

import time
last_action_time = 0
cooldown = 1  # seconds


# ---------------- PATHS ----------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "gesture_model.pt")
LABEL_PATH = os.path.join(BASE_DIR, "models", "label_classes.npy")
TASK_PATH = os.path.join(BASE_DIR, "hand_landmarker.task")

# ---------------- LOAD MODEL ----------------

labels = np.load(LABEL_PATH)
model = GestureANN(num_classes=len(labels))
model.load_state_dict(torch.load(MODEL_PATH))
model.eval()

# ---------------- LOAD ACTION MAPPING ----------------

gesture_config = load_gestures()
action_map = {g["name"]: g["action"] for g in gesture_config}

# ---------------- MEDIAPIPE TASKS ----------------

base_options = python.BaseOptions(model_asset_path=TASK_PATH)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)
detector = vision.HandLandmarker.create_from_options(options)

# ---------------- CAMERA ----------------

cap = cv2.VideoCapture(0)

print("🚀 Gesture engine started")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror camera

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp_image = mp_image = None

    from mediapipe import Image, ImageFormat
    mp_image = Image(image_format=ImageFormat.SRGB, data=rgb)

    result = detector.detect(mp_image)

    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:

            landmarks = []
            for lm in hand_landmarks:
                landmarks.extend([lm.x, lm.y, lm.z])

            X = torch.tensor([landmarks], dtype=torch.float32)

            with torch.no_grad():
                output = model(X)
                pred = torch.argmax(output, dim=1).item()

            gesture_name = labels[pred]

            # -------- DYNAMIC ACTION EXECUTION --------
            if gesture_name in action_map:
                current_time = time.time()

                if current_time - last_action_time > cooldown:
                    action = action_map[gesture_name]

                    if action == "volume_up":
                        pyautogui.press("volumeup")

                    elif action == "volume_down":
                        pyautogui.press("volumedown")

                    elif action == "next_slide":
                        pyautogui.press("right")

                    elif action == "prev_slide":
                        pyautogui.press("left")

                    elif action == "pause":
                        pyautogui.press("space")

                    last_action_time = current_time


            cv2.putText(frame, gesture_name,
                        (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2)

    cv2.imshow("Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
