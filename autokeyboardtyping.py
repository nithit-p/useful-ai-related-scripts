import pyautogui
import time

# Text to type
text = """Text@*(!*@^%#)_+|:"<>?~`\\"""

# Configurable delays
FOCUS_DELAY = 5      # seconds to focus the target window
TYPING_SPEED = 0.01  # seconds between keystrokes

# Delay so you can click into input field
print(f"You have {FOCUS_DELAY} seconds to focus the input field...")
time.sleep(FOCUS_DELAY)

# All characters that require SHIFT on a standard US keyboard layout
SHIFT_CHARS = {
    "~": "`",
    "!": "1", "@": "2", "#": "3", "$": "4", "%": "5",
    "^": "6", "&": "7", "*": "8", "(": "9", ")": "0",
    "_": "-", "+": "=",
    "{": "[", "}": "]", "|": "\\",
    ":": ";", "\"": "'",
    "<": ",", ">": ".", "?": "/",
}

# Characters that map to named pyautogui keys
SPECIAL_KEYS = {
    " ":  "space",
    "\n": "enter",
    "\t": "tab",
    "\b": "backspace",
    "\x1b": "escape",
}

for char in text:
    if char in SPECIAL_KEYS:
        pyautogui.press(SPECIAL_KEYS[char])

    elif char.isupper():
        pyautogui.keyDown("shift")
        pyautogui.press(char.lower())
        pyautogui.keyUp("shift")

    elif char in SHIFT_CHARS:
        pyautogui.keyDown("shift")
        pyautogui.press(SHIFT_CHARS[char])
        pyautogui.keyUp("shift")

    else:
        # Covers: lowercase letters, digits, and unshifted punctuation
        # (`, -, =, [, ], \, ;, ', ,, ., /)
        pyautogui.press(char)

    time.sleep(TYPING_SPEED)