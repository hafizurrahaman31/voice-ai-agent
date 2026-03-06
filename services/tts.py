from gtts import gTTS
import os

def text_to_speech(text):

    filename = "response.mp3"

    tts = gTTS(text=text, lang="en")

    tts.save(filename)

    print("Audio file created:", os.path.abspath(filename))

    return filename