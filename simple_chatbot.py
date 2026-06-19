def chatbot():

    print("Hello! I am a simple chatbot.")
    print("Type 'bye' to exit.\n")

    while True:

        user_message = input("You: ").lower()

        if user_message == "hello":

            print("Bot: Hi!")

        elif user_message == "how are you":

            print("Bot: I am fine, thanks!")

        elif user_message == "bye":

            print("Bot: Goodbye!")
            break

        else:

            print("Bot: Sorry, I don't understand.")

chatbot()