import ollama
client=ollama.Client(host="http://localhost:11434")
messages = []
m=int(input("""select which model
        1.qwen2.5
        2.llama3.2
        """))
if m==1:
    model="qwen2.5:3b"
elif m==2:
    model="llama3.2"
while True:
    question=input("Enter the question:")

    if question.lower()=="exit":
        print("Goodbye")
        break

    if question.startswith("/summarize"):
        print("Summarize command detected")
        parts = question.split()
        if len(parts)<2:
            print("Please provide a filename")
        else:    
            if parts[1].endswith(".txt"):
                print(parts[1])
                file = open(parts[1], "r")
                content = file.read()
                file.close()
                messages.append({
                    "role":"user",
                    "content":"Summarize this content in just 1 line:"+content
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
            else:
                print("Invalid file name")
    
    else:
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