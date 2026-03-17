from chatbot_model import get_bot_response

while True:
    user = input("You: ")
    response = get_bot_response(user)
    print("Bot:", response)