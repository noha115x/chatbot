import random
import datetime

first_word = ["hey", "good morning", "welcome", "good evening", "hi", "hello"]
responses = ["hey!", "hi there!", "nice to meet you!", "hello!"]

chat_log = open("chat_log.txt", "a")

print("chat_bot: Hi! I am your chatbot")
print("Say 'bye' when you end the chat\n")

while True:
    user_input = input("you: ").lower()
    chat_log.write(f"you: {user_input}\n")

    if user_input in first_word:
        reply = random.choice(responses)

    elif "how are you" in user_input:
        reply = "I am fine, thank you"

    elif "time" in user_input:
        reply = "The current time is " + datetime.datetime.now().strftime("%H:%M:%S")

    elif "date" in user_input:
        reply = "Today's date is " + datetime.datetime.now().strftime("%Y-%m-%d")

    elif user_input == "bye":
        reply = "goodbye! have a nice time"
        print(f"bot: {reply}")
        chat_log.write(f"bot: {reply}\n")
        break

    else:
        reply = "I am not understanding you"

    print(f"bot: {reply}")
    chat_log.write(f"bot: {reply}\n")

chat_log.close()
