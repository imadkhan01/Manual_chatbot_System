import re
 

responses = {
    "hi": "Hey! How are you?.how can I assist you today? 😊",
    "hello": "Hi there! ,   I am here to help! 😊",
    "how are you": "I'm just a bot, but I'm doing great! What about you?",
    "what is your name": "I'm your personal Assistant 🤖 Created by  Mr IMAD KHAN . I am here to help you ",
    "bye": " Happay to help ,Goodbye! Have a nice day! 👋",
    "thank you": "You're welcome! If you need anything else, just ask! 😊",
    "thanks": "Anytime! 😊  But Thanks to Imad Khan!",
    "help": "I can help you  with any thing but I am not very much advance but i will try!.",
    "mehran": "Mehran is a car brand, but if you're referring to something else, please clarify!",
    "imad khan":"Imad khan is the devloper of this chatbot, a talented individual with a passion for coding!",
    "what can you do": "I can assist you with various tasks, answer questions, and provide information. Just ask!",
    "what is your purpose": "My purpose is to assist you with your queries and provide helpful responses.",
    "who created you": "I was created by Imad Khan, a talented developer!",
    "default": "I'm not sure how to respond to that. Can you please rephrase?",

}

def chatbot_response(user_input):
    user_input=user_input.lower()
    for key in responses:
        if re.search(key,user_input):
            return responses[key]
    return responses["default"]


def chatbot():
    print("Welcome to your personal Assistant 🤖,Created by IMAD KHAN")
    print ("if you want to exit just type 'bye' or 'exit'")

    while True:
        user_input=input("You:  ")
        if user_input.lower() in ['bye', 'exit']:
            print("Chatbot: Goodbye! Have a nice day! 👋")
            break

        response= chatbot_response(user_input)
        print("Chatbot: ", response)


# run the chatbot
chatbot()