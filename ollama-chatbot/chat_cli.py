import ollama
client=ollama.Client(host="http://localhost:11434")
messages = []
m=int(input("""select which model and write its name
        1.qwen2.5
        2.llama3.2
        :"""))
if m==1:
    model="qwen2.5:3b"
elif m==2:
    model="llama3.2"
while True:
    question=input("Enter the question:")

    if question.lower()=="exit":
        print("Goodbye")
        break
    messages.append({
        "role":"user",
        "content":question
    })
    response=client.chat(
        model=model,
        messages=messages
    )
    messages.append({
        "role":"assistant",
        "content":response.message.content
    })
    print(response.message.content)