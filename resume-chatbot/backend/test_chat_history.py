from chat_history import save_chat, get_chat_history

user_id = 3

# Test saving a conversation
result = save_chat(
    user_id,
    "What programming languages do I know?",
    "You know Python, Java, MySQL, HTML, CSS and JavaScript."
)

print(result)

# Test retrieving conversations
history = get_chat_history(user_id)

print("\nPrevious Conversations:")

for question, answer, created_at in history:

    print("\nQuestion:", question)
    print("Answer:", answer)
    print("Date:", created_at)