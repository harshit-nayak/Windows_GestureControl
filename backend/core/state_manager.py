class StateManager:
    def __init__(self):
        self.current_gesture = "None"
        self.current_confidence = 0.0
        self.active = True
        self.trigger_history = []
