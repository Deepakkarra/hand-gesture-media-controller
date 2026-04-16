def detect_gesture(landmarks):
    if not landmarks or len(landmarks) < 21:
        return None

    # ✊ FIST (all fingers down) → PAUSE
    if (
        landmarks[8][2] > landmarks[6][2] and
        landmarks[12][2] > landmarks[10][2] and
        landmarks[16][2] > landmarks[14][2] and
        landmarks[20][2] > landmarks[18][2]
    ):
        return "pause"

    # 🖐️ OPEN HAND (all fingers up) → PLAY
    if (
        landmarks[8][2] < landmarks[6][2] and
        landmarks[12][2] < landmarks[10][2] and
        landmarks[16][2] < landmarks[14][2] and
        landmarks[20][2] < landmarks[18][2]
    ):
        return "play"

    # ☝️ Index finger → Volume Up
    if (
        landmarks[8][2] < landmarks[6][2] and
        landmarks[12][2] > landmarks[10][2]
    ):
        return "volume_up"

    # ✌️ Two fingers → Volume Down
    if (
        landmarks[8][2] < landmarks[6][2] and
        landmarks[12][2] < landmarks[10][2]
    ):
        return "volume_down"

    return None
