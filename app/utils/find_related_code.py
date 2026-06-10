from sentence_transformers import SentenceTransformer
import chromadb

from app.utils.build_query import build_query

import ollama

def get_embedding(text: str):
    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )

    return response["embeddings"][0]


client = chromadb.PersistentClient(
    path="./chroma"
)

collection = client.get_or_create_collection(
    name="frontend_repo"
)

def find_related_code(
    requirements: dict,
    top_k: int = 5,
):
    query = build_query(requirements)

    embedding = get_embedding(query)


    result = collection.query(
        query_embeddings=[embedding],
        n_results=top_k,
    )

    return result