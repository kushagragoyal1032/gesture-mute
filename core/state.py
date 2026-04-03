import time

class AppState:
    def __init__(self, cooldown):
        self.cooldown = cooldown
        self.last_trigger = 0

    def can_trigger(self):
        return time.time() - self.last_trigger > self.cooldown

    def trigger(self):
        self.last_trigger = time.time()