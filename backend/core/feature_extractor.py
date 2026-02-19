import numpy as np

def extract_features(landmarks):
    base = landmarks[0]

    features = []
    for lm in landmarks:
        features.extend([
            lm.x - base.x,
            lm.y - base.y,
            lm.z - base.z
        ])

    return np.array(features, dtype=np.float32)
