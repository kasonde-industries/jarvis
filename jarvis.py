from datetime import datetime
import webbrowser

print("JARVIS online. Type 'quit' to shut me down.")

while True:
    command = input("You: ").lower().strip()

    if command == "time":
        print("JARVIS: It's", datetime.now().strftime("%H:%M"))
    elif command == "youtube":
        webbrowser.open("https://youtube.com")
        print("JARVIS: Opening YouTube.")
    elif command == "quit":
        print("JARVIS: Shutting down. Don't touch anything.")
        break
    else:
        print("JARVIS: I don't know that one yet. Teach me.")
