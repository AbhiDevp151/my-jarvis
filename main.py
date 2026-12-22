from brain import ask_jarvis
from audio_in import listen
from audio_out import speak

def main():
    print("Jarvis voice mode ready.")
    speak("Jarvis online and ready.")

    while True:
        choice = input("\nPress Enter to talk (or type command / 'quit'): ").strip()
        if choice.lower() in {"quit", "exit"}:
            speak("Shutting down.")
            print("Jarvis: Shutting down.")
            break

        user_text = choice if choice else listen(duration=5)
        if not user_text:
            print("Kuch sunai nahi diya, phir se try karo.")
            continue

        print(f"You: {user_text}")
        if any(word in user_text.lower() for word in ("quit", "exit", "shut down")):
            speak("Shutting down.")
            print("Jarvis: Shutting down.")
            break

        reply = ask_jarvis(user_text)
        print(f"Jarvis: {reply}")
        speak(reply)

if __name__ == "__main__":
    main()