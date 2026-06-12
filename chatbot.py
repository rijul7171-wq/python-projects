#Chatbot
def chatbot_response(user_choice):
    user_choice = user_choice.lower()

    if "hello" in user_choice or "hi" in user_choice:
        return "Hello! How can I help you today?"
    
    elif "how are you" in user_choice:
        return "I am doing great, Thanks for asking."
    
    elif "your name" in user_choice:
        return "I am a simple python chatbot made by you "
    elif "favourite sport" in user_choice:
        return "My favourite sport is football"
    elif "company" in user_choice:
        return "I am a chatbot made for cheerkraft"
    elif "offer" in user_choice:
        return "We offer costumized photo frames , cups etc."
       
    elif "bye" in user_choice:
        return "Goodbye! Have a good day."
    
    else:
        return "Sorry, I didn't understand that."
    

print("Welcome to our chatbot")
print("Chatbot : Hello! Type something (type 'bye' to exit)")

while(True):
    user = input("You: ")

    response = chatbot_response(user)
    
    print("Chatbot: ",response)

    if "bye" in user.lower():
        break