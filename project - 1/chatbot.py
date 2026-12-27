# print ("Bot: Hello Type 'exit' to quit.")

# while True:
#     user_input = input ("You : ").lower().strip()

#     if user_input == "exit" :
#         print ("Bot: Goodbye!")
#         break

#     print ("Bot: You said",user_input)


responses = {
    "hi" : "Hi there !",
    "hello": "Hello! how can I help you ?",
    "how are you": "I am fine, Thank you!",
    "what is your name" : "I am Zbot , your chatbot",
    "what is ai" : "Ai means making machines do smart tasks",
    "help":"You can say hi, ask my name,or ask what is ai.",
    "thanks":"You are welcome!",
}

print ("Bot : Hello ! Type 'exit' to quit")

while True :
    user_input = input ("You: ").lower().strip()

    if user_input == "exit" or user_input == "bye" :
        print ("Bot: Goodbye!")
        break

    reply = responses.get(user_input,"I do not understand.")
    print ("Bot:",reply)