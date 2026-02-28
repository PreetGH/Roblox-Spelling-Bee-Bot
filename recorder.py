import pyaudio
import wave
import sys
import transcriber
import typout_spelling
import winsound
from pynput.keyboard import Key, Listener

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1 if sys.platform == 'darwin' else 2
RATE = 44100
RECORD_SECONDS = 3
OUTPUT_FILENAME = 'desktop_audio.wav'

device_index = 2

def show(key):
    if key == Key.ctrl_l:
        p = pyaudio.PyAudio()  # Create fresh instance each time
        try:
            print(f"Recording from: {p.get_device_info_by_index(device_index)['name']}")
            stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True,
                            frames_per_buffer=CHUNK, input_device_index=device_index)
            print("Recording...")
            frames = []

            for _ in range(0, RATE // CHUNK * RECORD_SECONDS):
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)

            print('Done')
            stream.stop_stream()
            stream.close()

            with wave.open(OUTPUT_FILENAME, 'wb') as wf:
                wf.setnchannels(CHANNELS)
                wf.setsampwidth(p.get_sample_size(FORMAT))
                wf.setframerate(RATE)
                wf.writeframes(b''.join(frames))

            print(f'Saved to {OUTPUT_FILENAME}')
        except Exception as e:
            print(f'Recording error: {e}')
            winsound.PlaySound('sounds/error.wav', winsound.SND_FILENAME)
            return
        finally:
            p.terminate()  # Always release audio device

        # --- Transcription (separate try/except) ---
        try:
            transcript = transcriber.transcribe()
            if transcript is None:
                print('Transcription returned nothing (audio may be unclear)')
                winsound.PlaySound('sounds/error.wav', winsound.SND_FILENAME)
                return
            print(f'Transcript: {transcript}')
            word = transcript.split()[-1]
            print(f'Typing word: "{word}"')
        except Exception as e:
            print(f'Transcription error: {e}')
            winsound.PlaySound('sounds/error.wav', winsound.SND_FILENAME)
            return

        # --- Typing (separate try/except) ---
        try:
            typout_spelling.type_word(word)
            print('Typed successfully!')
        except Exception as e:
            print(f'Typing error: {e}')
            winsound.PlaySound('sounds/error.wav', winsound.SND_FILENAME)

    if key == Key.esc:
        return False

with Listener(on_press=show) as listener:
    listener.join()