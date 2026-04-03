import cv2
import os

from config import MODEL_PATH, PINCH_THRESHOLD, COOLDOWN, WINDOW_NAME
from vision.hand_tracker import HandTracker
from gesture.detector import GestureDetector
from controller.mic_controller import MicController
from core.state import AppState

# -----------------------------
# VALIDATE MODEL
# -----------------------------
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

# -----------------------------
# INIT COMPONENTS
# -----------------------------
tracker = HandTracker(MODEL_PATH)
gesture = GestureDetector(PINCH_THRESHOLD)
controller = MicController()
state = AppState(COOLDOWN)

cap = cv2.VideoCapture(0)

# -----------------------------
# MAIN LOOP
# -----------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = tracker.process(rgb)

    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:

            pinch, dist = gesture.is_pinch(hand_landmarks)

            thumb = hand_landmarks[4]
            index = hand_landmarks[8]

            h, w, _ = frame.shape
            x1, y1 = int(thumb.x * w), int(thumb.y * h)
            x2, y2 = int(index.x * w), int(index.y * h)

            cv2.line(frame, (x1, y1), (x2, y2), (0,255,0), 2)

            if pinch and state.can_trigger():
                app = controller.toggle()
                print(f"Toggled in {app}")
                state.trigger()

    cv2.putText(frame, "Pinch 🤏 to Toggle Mic", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    cv2.imshow(WINDOW_NAME, frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()