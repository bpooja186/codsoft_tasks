def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    elif "your name" in user_input:
        return "I am a rule-based chatbot created for CODSOFT internship."

    elif "what is ai" in user_input or "artificial intelligence" in user_input:
        return "Artificial Intelligence is the simulation of human intelligence in machines."

    elif "help" in user_input:
        return "Sure! You can ask me about AI, internship tasks, or general questions."

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day 👋"

    else:
        return "Sorry, I didn't understand that. Can you please rephrase?"


# Main Program
print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ")
    response = chatbot_response(user)
    print("Bot:", response)

    if "bye" in user.lower():
        break
