
import speech_recognition as sr

# Create recognizer object
recognizer = sr.Recognizer()

# Load audio file
audio_file = sr.AudioFile("audio.wav")

with audio_file as source:
    audio_data = recognizer.record(source)

# Convert speech into text
try:
    text = recognizer.recognize_google(
        audio_data,
        language="en-US"
    )

    print("Recognized Text:")
    print(text)

except sr.UnknownValueError:
    print("Sorry! Speech could not be understood.")

except sr.RequestError:
    print("Could not connect to the speech recognition service.")

Add-Type -AssemblyName System.Speech

$speech = New-Object System.Speech.Synthesis.SpeechSynthesizer
$speech.SetOutputToWaveFile("$PWD\audio.wav")
$speech.Speak("Hello, welcome to Natural Language Processing. Speech recognition converts spoken words into text.")
$speech.Dispose()

Write-Host "audio.wav created successfully!"