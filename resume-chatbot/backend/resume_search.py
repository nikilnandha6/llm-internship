
from vector_database import collection
from embedding_generator import generate_embedding


def search_resume(question, user_id, top_k=3):

    print("\nSearching for:", question)
    print("User ID:", user_id)
    print("Total records:", collection.count())

    question_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        where={"user_id": user_id}
    )

    print("\nSearch results:")
    print(results)

    documents = results["documents"][0]

    print("\nRetrieved chunks:", len(documents))

    return documents
