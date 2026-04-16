import pyautogui

def play():
    pyautogui.press("playpause")
    print("Play")

def pause():
    pyautogui.press("playpause")
    print("Pause")

def volume_up():
    pyautogui.press("volumeup")
    print("Volume Up")

def volume_down():
    pyautogui.press("volumedown")
    print("Volume Down")
