from collections import deque
import numpy as np

class MotionDetector:
    def __init__(self):
        self.history = deque(maxlen=10)

    def update(self, x_pos):
        self.history.append(x_pos)

        if len(self.history) < 10:
            return None

        diff = self.history[-1] - self.history[0]

        if diff > 0.2:
            self.history.clear()
            return "Swipe Right"

        elif diff < -0.2:
            self.history.clear()
            return "Swipe Left"

        return None
