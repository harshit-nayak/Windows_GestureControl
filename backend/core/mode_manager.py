class ModeManager:
    def __init__(self):
        self.current_mode = "Normal"

    def set_mode(self, mode):
        self.current_mode = mode

    def get_mode(self):
        return self.current_mode
