import speech_recognition as sr

def transcribe():
    AUDIO_FILE = 'desktop_audio.wav'

    r = sr.Recognizer()

    with sr.AudioFile(AUDIO_FILE) as source:
        audio = r.record(source)
        try:
            return (r.recognize_google(audio))
        except:
            print('transcription failed')