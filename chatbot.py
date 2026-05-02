# Chatbot with selectable choices

def chatbot_response(choice):
    if choice == "1":
        return "Hello! How can I help you today?"
    elif choice == "2":
        return "I'm just a bot, but I'm doing great! How about you?"
    elif choice == "3":
        return "I am PyBot, your friendly chatbot!"
    elif choice == "4":
        return "Goodbye! Have a nice day!"
    else:
        return "Invalid choice. Please select a number from 1 to 4."

# Main loop
while True:
    print("\nSelect an option:")
    print("1. Greet the bot")
    print("2. Ask how the bot is")
    print("3. Ask the bot's name")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")
    response = chatbot_response(choice)
    print("PyBot:", response)

    if choice == "4":
        break
