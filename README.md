# 🐝 Roblox Spelling Bee Bot

A Python bot that listens to the Spelling Bee game audio, transcribes the word being spoken, and automatically types and submits it for you.

---

## Requirements

Before running, make sure you have the following installed:

- Python 3.x
- `pyaudio`
- `speechrecognition`
- `pynput`
- `keyboard`

Install them all at once:
```bash
pip install pyaudio speechrecognition pynput keyboard
```

You'll also need **Stereo Mix** enabled as a recording device in your Windows sound settings so the bot can hear your game audio.
Also you will need to open the whole folder in the IDE you are using, the steps may vary

---

## How to Use

1. Open Roblox and start a **Spelling Bee** game
2. Run `recorder.py`
3. When a word is announced in-game, press **Left Ctrl** to start a 2-second recording
4. The bot will transcribe the audio, pick out the last word it heard, and **automatically type and submit it** in-game
5. Press **Esc** to exit the program

---

## Files

| File | Description |
|---|---|
| `recorder.py` | Main script — handles recording and orchestrates everything |
| `transcriber.py` | Converts the recorded audio to text via Google Speech Recognition |
| `typout.py` | Types the word letter by letter and presses Enter |

---

## Tips

- Make sure the in-game volume is turned up before recording
- If transcription fails, the audio may have been too quiet or unclear — try again

- The typing speed is randomised slightly to appear more natural
