import keyboard
import random
import time

def type_word(text):
    for char in text:
        keyboard.press_and_release(char)
        time.sleep(random.uniform(0.065, 0.290))
    keyboard.press_and_release('enter')