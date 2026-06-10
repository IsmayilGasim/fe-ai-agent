# import subprocess

# subprocess.run([
#     "git",
#     "clone",
#     "https://gitlab.ibar.az/tribes/physical-tribe/abb-backoffice-branch-internal-transfers-mf.git"
# ])

from pathlib import Path
from chromadb import PersistentClient
client = PersistentClient(path="./chroma")
collection = client.get_or_create_collection(
    name="frontend_repo"
)

class GitLabRepo:

    def index_repo(repo_path: str):

        repo_path = Path(repo_path)

        extensions = {
            ".tsx",
            ".ts",
            ".jsx",
            ".js",
        }

        for file in repo_path.rglob("*"):

            if file.suffix not in extensions:
                continue

            try:

                content = file.read_text(
                    encoding="utf-8",
                    errors="ignore",
                )

                collection.add(
                    ids=[str(file)],
                    documents=[content],
                )

            except Exception as ex:
                print(ex)

