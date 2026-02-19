import pyautogui
import keyboard
import webbrowser

def execute(action):

    if not action:
        return

    if action.startswith("key:"):
        keyboard.send(action.replace("key:", ""))

    elif action == "volume_up":
        pyautogui.press("volumeup")

    elif action == "volume_down":
        pyautogui.press("volumedown")

    elif action == "next_track":
        pyautogui.press("nexttrack")

    elif action == "previous_track":
        pyautogui.press("prevtrack")

    elif action == "scroll_up":
        pyautogui.scroll(300)

    elif action == "scroll_down":
        pyautogui.scroll(-300)

    elif action == "open_browser":
        webbrowser.open("https://google.com")
