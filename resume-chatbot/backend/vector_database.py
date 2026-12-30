
import chromadb

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path="chroma_db"
)

# Create or access the resume collection
collection = client.get_or_create_collection(
    name="resume_collection"
)


def store_chunks(user_id, resume_id, chunks, embeddings):

    for index, chunk in enumerate(chunks):

        collection.add(
            ids=[
                f"user_{user_id}_resume_{resume_id}_chunk_{index}"
            ],

            documents=[chunk],

            embeddings=[embeddings[index]],

            metadatas=[{
                "user_id": user_id,
                "resume_id": resume_id
            }]
        )

    return "Resume chunks stored successfully"