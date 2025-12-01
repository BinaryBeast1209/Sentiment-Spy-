from colorama import init, Fore
from textblob import TextBlob

init(autoreset=True)

print(Fore.CYAN + "👋 Welcome! Your Sentiment Analyzer is ready.\n")

name = input("What's your name? ").strip()
if not name:
    name = "Mystery Agent"

print(Fore.GREEN + f"\nGlad to have you here, {name}! 🕵️")

conversation_log = []

print(
    Fore.YELLOW
    + "\nAvailable commands:\n"
    " - history : view analyzed messages\n"
    " - reset   : clear conversation log\n"
    " - exit    : quit the program\n"
)

while True:
    user_input = input(Fore.WHITE + "\nEnter text: ").strip()

    if user_input == "":
        print(Fore.MAGENTA + "You didn't type anything.")
        continue

    if user_input.lower() == "exit":
        print(Fore.CYAN + "\nGoodbye! System shutting down. 👋")
        break

    if user_input.lower() == "reset":
        conversation_log.clear()
        print(Fore.BLUE + "Conversation history cleared.")
        continue

    if user_input.lower() == "history":
        if not conversation_log:
            print(Fore.MAGENTA + "No messages recorded yet.")
        else:
            print(Fore.YELLOW + "\n📜 Conversation Log:")
            for text, score, senti in conversation_log:
                if senti == "Positive":
                    c, e = Fore.GREEN, "😊"
                elif senti == "Negative":
                    c, e = Fore.RED, "😢"
                else:
                    c, e = Fore.YELLOW, "😐"
                print(c + f"{e} {text}  |  Polarity: {score:.3f}  [{senti}]")
        continue

    score = TextBlob(user_input).sentiment.polarity

    if score > 0.25:
        senti = "Positive"
        c, e = Fore.GREEN, "😊"
    elif score < -0.25:
        senti = "Negative"
        c, e = Fore.RED, "😢"
    else:
        senti = "Neutral"
        c, e = Fore.YELLOW, "😐"

    conversation_log.append((user_input, score, senti))
    print(c + f"{e} Sentiment: {senti} | Score: {score:.3f}")
