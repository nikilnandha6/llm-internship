
import ollama

client = ollama.Client(host="http://localhost:11434")


def generate_embedding(text):

    response = client.embed(
        model="nomic-embed-text",
        input=text
    )

    embedding = response["embeddings"][0]

    return embedding
