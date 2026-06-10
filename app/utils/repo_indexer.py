from pathlib import Path

ALLOWED_EXTENSIONS = {
    ".tsx",
    ".ts",
    ".jsx",
    ".js"
}


def load_repo_files(repo_path: str):

    files = []

    for file in Path(repo_path).rglob("*"):

        if file.suffix not in ALLOWED_EXTENSIONS:
            continue

        try:
            content = file.read_text(
                encoding="utf-8",
                errors="ignore"
            )

            files.append({
                "path": str(file),
                "content": content
            })

        except:
            pass

    return files