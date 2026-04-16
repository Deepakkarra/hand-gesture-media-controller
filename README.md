# ✋ Gesture-Based Media Controller (Python)

## 📌 Overview

This project is a **Gesture-Based Media Controller** built using Python. It allows users to control media playback and system volume using **hand gestures captured through a webcam**.

The system uses **computer vision** techniques to detect hand landmarks and interpret gestures in real time.

---

## 🎯 Features

* ✊ **Fist (Closed Hand)** → Pause media
* 🖐️ **Open Hand** → Play media
* ☝️ **Index Finger Up** → Volume Up
* ✌️ **Two Fingers Up** → Volume Down
* 📷 Real-time hand tracking using webcam

---

## 🛠️ Technologies Used

* Python 3.10
* OpenCV (cv2)
* MediaPipe
* PyAutoGUI

---

## 📁 Project Structure

```
gesture-media-controller/
│
├── main.py
├── controller/
│   ├── gesture_logic.py
│   └── media_control.py
│
├── utils/
│   └── hand_tracker.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd gesture-media-controller
```

### 2. Create Virtual Environment

```bash
python3.10 -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install mediapipe opencv-python pyautogui
```

---

## ▶️ How to Run

```bash
python main.py
```

---

## 🎮 How It Works

* The webcam captures live video.
* MediaPipe detects **21 hand landmarks**.
* Gesture logic interprets finger positions.
* PyAutoGUI sends system media commands.

---

## ⚠️ Requirements

* Python **3.10** (Important for MediaPipe compatibility)
* Webcam enabled
* Good lighting conditions

---

## 🚀 Future Enhancements

* 🎚️ Volume control using finger distance
* 🖥️ On-screen UI for gesture feedback
* 🤖 AI-based gesture recognition
* 🎤 Voice control integration

---

## 📌 Notes

* Run the program in a well-lit environment for better accuracy.
* Keep your hand clearly visible to the camera.
* Avoid fast/random hand movements.

---

## 👨‍💻 Author

Deepak Karra

---

## ⭐ Conclusion

This project demonstrates how **computer vision and gesture recognition** can be used to create intuitive human-computer interaction systems.
