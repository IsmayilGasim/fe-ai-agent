from pathlib import Path
from sentence_transformers import SentenceTransformer
import chromadb

model = None

def get_model():
    global model

    if model is None:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    return model

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="frontend_repo"
)

ALLOWED_EXTENSIONS = {
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
}


def index_repo(repo_path: str):

    repo_path = Path(repo_path)

    for file in repo_path.rglob("*"):

        if file.suffix not in ALLOWED_EXTENSIONS:
            continue

        try:

            content = file.read_text(
                encoding="utf-8",
                errors="ignore",
            )

            document = f"""
PATH:
{file}

CODE:
{content}
"""

            embedding = get_model().encode(
                document
            ).tolist()

            collection.add(
                ids=[str(file)],
                documents=[document],
                embeddings=[embedding],
                metadatas=[
                    {
                        "path": str(file)
                    }
                ],
            )

            print(f"Indexed: {file}")

        except Exception as ex:

            print(
                f"Error: {file}",
                ex,
            )