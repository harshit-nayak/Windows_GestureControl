import cv2
import os
import numpy as np
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

print("🚀 Starting data collection...")

# ---------------- CONFIG ----------------

GESTURE_NAME = input("Enter gesture name: ").strip()
SAMPLES = 200

DATASET_DIR = os.path.join("dataset", GESTURE_NAME)
os.makedirs(DATASET_DIR, exist_ok=True)

# ---------------- LOAD TASK MODEL ----------------

MODEL_PATH = os.path.join("backend", "hand_landmarker.task")

if not os.path.exists(MODEL_PATH):
    print("❌ hand_landmarker.task not found!")
    exit()

BaseOptions = python.BaseOptions
HandLandmarker = vision.HandLandmarker
HandLandmarkerOptions = vision.HandLandmarkerOptions
VisionRunningMode = vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.IMAGE,
    num_hands=1
)

landmarker = HandLandmarker.create_from_options(options)

# ---------------- CAMERA ----------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera did not open")
    exit()

print("✅ Camera opened successfully")

count = 0

# ---------------- LOOP ----------------

while count < SAMPLES:
    ret, frame = cap.read()
    if not ret:
        break

    # Mirror camera
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

    result = landmarker.detect(mp_image)

    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:

            landmarks = []
            for lm in hand_landmarks:
                landmarks.extend([lm.x, lm.y, lm.z])

            np.save(
                os.path.join(DATASET_DIR, f"{count}.npy"),
                np.array(landmarks)
            )

            count += 1
            print(f"Saved: {count}")

    cv2.putText(
        frame,
        f"{GESTURE_NAME} : {count}/{SAMPLES}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Collecting Data", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

print("🎉 Data collection completed!")
