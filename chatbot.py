
# CodeAlpha Task 4 - Basic Chatbot

# Function to generate chatbot responses
def chatbot_response(user_message):

    # Convert message into lowercase
    user_message = user_message.lower().strip()

    # Predefined chatbot responses
    if user_message == "hello":
        return "Hi!"

    elif user_message == "how are you":
        return "I'm fine, thanks!"

    elif user_message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that message."


# Main chatbot program
def start_chatbot():

    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("You can type: hello, how are you, bye")
    print("Type 'bye' to end the conversation.")

    # Chat loop
    while True:

        # Get input from user
        user_message = input("\nYou: ")

        # Get chatbot response
        response = chatbot_response(user_message)

        # Display chatbot response
        print("Chatbot:", response)

        # Stop chatbot when user says bye
        if user_message.lower().strip() == "bye":
            break


# Run the chatbot
if __name__ == "__main__":
    start_chatbot()
