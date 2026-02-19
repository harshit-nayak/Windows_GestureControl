import os
import numpy as np
import uuid

DATASET_PATH = "dataset"

class DatasetService:

    def __init__(self):
        self.recording = False
        self.current_label = None
        self.samples_to_capture = 0
        self.captured = 0

    def start_recording(self, label, count):
        self.recording = True
        self.current_label = label
        self.samples_to_capture = count
        self.captured = 0

        folder = os.path.join(DATASET_PATH, label)
        os.makedirs(folder, exist_ok=True)

    def stop_recording(self):
        self.recording = False
        self.current_label = None
        self.samples_to_capture = 0
        self.captured = 0

    def process_landmarks(self, features):

        if not self.recording:
            return

        if self.captured >= self.samples_to_capture:
            self.stop_recording()
            return

        folder = os.path.join(DATASET_PATH, self.current_label)

        filename = f"{uuid.uuid4().hex}.npy"
        path = os.path.join(folder, filename)

        np.save(path, np.array(features))
        self.captured += 1

    def get_progress(self):
        return {
            "recording": self.recording,
            "label": self.current_label,
            "captured": self.captured,
            "target": self.samples_to_capture
        }
