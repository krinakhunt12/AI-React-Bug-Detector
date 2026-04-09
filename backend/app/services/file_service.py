import os
import zipfile
import shutil
from fastapi import UploadFile

ALLOWED_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx"}


async def save_upload(file: UploadFile, destination_dir: str) -> str:
    """Save uploaded ZIP file to disk and return its path."""
    os.makedirs(destination_dir, exist_ok=True)
    zip_path = os.path.join(destination_dir, file.filename)
    contents = await file.read()
    with open(zip_path, "wb") as f:
        f.write(contents)
    return zip_path


def extract_zip(zip_path: str, extract_to: str) -> None:
    """Extract a ZIP archive to the given directory."""
    os.makedirs(extract_to, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_to)


def get_react_files(root_dir: str) -> list[dict]:
    """
    Recursively walk the extracted directory and collect all
    .js/.jsx/.ts/.tsx files, skipping node_modules and build dirs.
    Returns a list of dicts: { "path": str, "source": str }
    """
    SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "coverage"}
    collected = []

    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Prune directories we never want to scan
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]

        for filename in filenames:
            ext = os.path.splitext(filename)[1].lower()
            if ext in ALLOWED_EXTENSIONS:
                full_path = os.path.join(dirpath, filename)
                relative_path = os.path.relpath(full_path, root_dir)
                try:
                    with open(full_path, "r", encoding="utf-8", errors="replace") as f:
                        source = f.read()
                    collected.append({"path": relative_path, "source": source})
                except Exception:
                    # Skip unreadable files silently
                    continue

    return collected


def cleanup(*paths: str) -> None:
    """Remove temporary upload/extract directories."""
    for path in paths:
        if os.path.exists(path):
            if os.path.isdir(path):
                shutil.rmtree(path, ignore_errors=True)
            else:
                os.remove(path)
