from gtts import gTTS
import os

text = "Hello! Welcome to Natural Language Processing."

tts = gTTS(text=text, lang='en', slow=False)

tts.save("output.mp3")

print("Text-to-Speech conversion successful!")
print("Audio saved as output.mp3")

os.startfile("output.mp3")