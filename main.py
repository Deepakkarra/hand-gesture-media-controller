import cv2
import time
from utils.hand_tracker import HandTracker
from controller.gesture_logic import detect_gesture
from controller.media_control import *

tracker = HandTracker()
cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 1  # seconds

while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)

    landmarks, frame = tracker.get_hand_landmarks(frame)
    gesture = detect_gesture(landmarks)

    current_time = time.time()

    if gesture and (current_time - last_action_time > cooldown):

        if gesture == "play":
            play()

        elif gesture == "pause":
            pause()

        elif gesture == "volume_up":
            volume_up()

        elif gesture == "volume_down":
            volume_down()

        last_action_time = current_time

    cv2.imshow("Gesture Media Controller", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
