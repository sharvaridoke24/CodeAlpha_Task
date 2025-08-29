# Basic Rule-Based Chatbot

def chatbot():
    print("Chatbot: Hello! I'm your simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print("Chatbot: Hi there!")
        elif user_input in ["how are you", "how r u"]:
            print("Chatbot: I'm fine, thanks! How about you?")
        elif user_input in ["i am fine", "i'm good", "good"]:
            print("Chatbot: Great to hear that!")
        elif user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a nice day 🙂")
            break
        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()