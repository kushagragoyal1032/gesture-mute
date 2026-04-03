import math

class GestureDetector:
    def __init__(self, threshold):
        self.threshold = threshold

    def distance(self, p1, p2):
        return math.hypot(p1.x - p2.x, p1.y - p2.y)

    def is_pinch(self, landmarks):
        thumb = landmarks[4]
        index = landmarks[8]

        dist = self.distance(thumb, index)
        return dist < self.threshold, dist