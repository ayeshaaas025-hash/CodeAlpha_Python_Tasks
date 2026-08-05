def basic_chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        # User se input lena
        user_input = input("You: ").strip()
        
        # Rule-based predefined replies
        if user_input == "hello":
            print("Client: Hi!")
        elif user_input == "how are you":
            print("Client: I'm fine, thanks!")
        elif user_input == "bye":
            print("Client: Goodbye!")
            break
        else:
            print("Client: I didn't understand that.")

if __name__ == "__main__":
    basic_chatbot()
