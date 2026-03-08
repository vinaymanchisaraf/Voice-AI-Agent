from gtts import gTTS
import uuid

def generate_voice(text):

    file_name = f"response_{uuid.uuid4()}.mp3"

    tts = gTTS(text)

    tts.save(file_name)

    return file_name