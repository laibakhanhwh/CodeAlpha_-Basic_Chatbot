def run_chatbot():
    print(" CodeAlpha Rule-Based Chatbot")
    print("Type your message below. Say 'bye' to exit.\n")

    while True:
        user_msg = input("You: ").lower().strip()
        
        if not user_msg:
            print("Chatbot: Please type something!")
            continue

        if "hello" in user_msg | "hi" in user_msg:
            print("Chatbot: Hi! How can I help you today?")
        elif "how are you" in user_msg:
            print("Chatbot: I'm fine, thanks! How about you?")
        elif "bye" in user_msg | "goodbye" in user_msg:
            print("Chatbot: Goodbye! Have a great day ahead!")
            break 
        else:
            print("Chatbot: I'm sorry, I don't understand that. Try saying 'hello', 'how are you', or 'bye'.")

run_chatbot()