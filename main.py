import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

print("Choose your voice:")
for i, voice in enumerate(voices):
    print(i, voice.name)

choice = int(input("Enter voice number: "))
selected_voice = voices[choice].id

while True:
    text = input("\nEnter your text (or type exit to stop): ")

    if text.lower() == "exit":
        print("Voice Agent stopped!")
        break

    engine.setProperty("voice", selected_voice)
    engine.setProperty("rate", 150)

    engine.say(text)
    engine.runAndWait()