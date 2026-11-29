
print("========================================")
print("          DECODELABS AI CHATBOT")
print("========================================")
print("Hello! Welcome to my chatbot.")
print("Type 'exit' to stop chatting.")
print("----------------------------------------")

# Knowledge Base: 5 different intents
knowledge_base = {
    "greeting": {
        "keywords": ["hello", "hi", "hey"],
        "response": "Hello! Nice to meet you!"
    },

    "wellbeing": {
        "keywords": ["how are you", "how are u"],
        "response": "I am doing great! How can I help you?"
    },

    "name": {
        "keywords": ["what is your name", "who are you"],
        "response": "I am DecodeLabs AI Chatbot."
    },

    "help": {
        "keywords": ["help", "what can you do"],
        "response": "I can answer simple questions and chat with you."
    },

    "thanks": {
        "keywords": ["thanks", "thank you"],
        "response": "You're welcome! Happy to help."
    }
}

# Continuous input loop
while True:

    # Get user input and sanitize it
    user_message = input("You: ").lower().strip()

    # Exit strategy
    if user_message in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! Have a nice day!")
        break

    # Check the knowledge base
    found_response = False

    for intent, details in knowledge_base.items():

        if user_message in details["keywords"]:
            print("Bot:", details["response"])
            found_response = True
            break

    # Fallback response
    if not found_response:
        print("Bot: Sorry, I don't understand that. Please try another question.")



    


