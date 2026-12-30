
from resume_processor import extract_resume_text
from text_chunker import split_text
from embedding_generator import generate_embedding
from vector_database import store_chunks


def process_resume(file_path, user_id, resume_id):

    # Step 1: Extract text from resume
    text = extract_resume_text(file_path)

    if not text.strip():
        raise ValueError("No readable text found in resume")

    # Step 2: Split text into chunks
    chunks = split_text(text)

    # Step 3: Generate embeddings
    embeddings = []

    for chunk in chunks:
        embedding = generate_embedding(chunk)
        embeddings.append(embedding)

    # Step 4: Store chunks and embeddings
    result = store_chunks(
        user_id,
        resume_id,
        chunks,
        embeddings
    )

    return {
        "message": result,
        "total_chunks": len(chunks)
    }
