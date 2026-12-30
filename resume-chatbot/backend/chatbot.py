
import ollama

from resume_search import search_resume

client = ollama.Client(
    host="http://localhost:11434"
)


def generate_answer(question, user_id):

    # Step 1: Retrieve relevant resume information
    context_chunks = search_resume(
        question,
        user_id
    )

    # Step 2: Check whether relevant information exists
    if not context_chunks:
        return "I couldn't find relevant information in your uploaded resumes."

    context = "\n\n".join(context_chunks)

    # Step 3: Create the prompt
    prompt = f"""
You are a resume-based chatbot.

Answer the question ONLY using the resume information
provided below.

Rules:
1. Do not use outside knowledge.
2. Do not invent information.
3. If the answer is unavailable, clearly say so.
4. Keep the answer simple and relevant.

RESUME INFORMATION:
{context}

QUESTION:
{question}

ANSWER:
"""

    # Step 4: Generate the answer
    response = client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
