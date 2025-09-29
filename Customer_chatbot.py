# Customer Support Chatbot - Command Line Version

# Define keyword categories
keywords = {
    "Billing": ["payment", "invoice", "bill", "charge"],
    "Technical": ["error", "problem", "not working", "issue"],
    "General": ["hours", "location", "contact"]
}

# Define responses
responses = {
    "Billing": "For billing questions, please check your account settings or contact billing support.",
    "Technical": "Please try restarting your device. If the problem persists, contact technical support.",
    "General": "Our business hours are 9 AM to 5 PM, Monday to Friday.",
    "Unknown": "I'm not sure I understand. Could you please rephrase your question?",
    "Escalate": "I understand this is frustrating. Let me connect you with a human representative."
}

# Classification logic
def classify_question(question):
    question = question.lower()
    
    # Escalation detection
    if any(word in question for word in ["angry", "frustrated", "not happy"]):
        return "Escalate"
    
    # Keyword matching
    match_counts = {category: sum(kw in question for kw in kw_list)
                    for category, kw_list in keywords.items()}
    
    best_match = max(match_counts, key=match_counts.get)
    return best_match if match_counts[best_match] > 0 else "Unknown"

# Chat loop
def chatbot():
    print("Welcome to Customer Support Chatbot! Type 'exit' to quit.\n")
    history = []

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("\nChatbot: Goodbye!")
            break

        category = classify_question(user_input)
        reply = responses[category]

        history.append(("You", user_input))
        history.append(("Bot", reply))

        print(f"Bot: {reply}")

    # Display chat history
    print("\n--- Chat History ---")
    for sender, message in history:
        print(f"{sender}: {message}")

# Run the chatbot
if __name__ == "__main__":
    chatbot()