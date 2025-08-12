print("chatbot:Hello! I'm Your friendly chatbot.Type 'bye' to exit. \n")
while True:
    user_input=input("You:").strip().lower()
    if user_input in ["hi","hello","hey"]:
        print("chatbot:HI there! How can I help you today?")
    elif "How are you" in user_input:
        print("chatbot:I'm just code ,but I'm feeling greaaat! How about you?")
    elif "Your name" in user_input:
        print("chatbot:I'm a chatbot 1.0,built with python!")
    elif "help" in user_input:
        print("chatbot:I can respond to greetings,tell your name,or just chat.")
    elif user_input in ["bye","quit","exit"]:
        print("chatbot:Goodbye! Have a great day!")
        break
    else:
        print("chatbot:sorry,I dont understand that yet.")
