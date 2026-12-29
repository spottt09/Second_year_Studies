import hashlib
import os

import chromadb
import ollama

client = chromadb.PersistentClient(path="./chromadb")
collection = client.get_or_create_collection(name="Mr.Horse_knowledge")


def split_text(text: str, chunk_size: int = 500, overlap: int = 75) -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    words = text.split()
    if not words:
        return []

    step = chunk_size - overlap
    chunks = []
    for i in range(0, len(words), step):
        chunks.append(" ".join(words[i : i + chunk_size]))
        if i + chunk_size >= len(words):
            break
    return chunks


def get_embedding(text):
    response = ollama.embed(model="nomic-embed-text", input=text)
    return response["embeddings"][0]


def load_knowledge(folder="knowledge"):
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Folder not found: {os.path.abspath(folder)}")

    seen = set()
    for filename in os.listdir(folder):
        if not filename.lower().endswith(".txt"):
            continue
        seen.add(filename)

        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8-sig") as file:
            content = file.read()
        file_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()

        old = collection.get(where={"source": filename}, limit=1)
        if old["metadatas"] and old["metadatas"][0].get("file_hash") == file_hash:
            continue  # file not changed

        # Embed first, so a failure here keeps the old data
        chunks = split_text(content)
        embeddings = [get_embedding("search_document: " + c) for c in chunks]

        collection.delete(where={"source": filename})
        if chunks:
            collection.add(
                ids=[f"{filename}_{i}" for i in range(len(chunks))],
                documents=chunks,
                embeddings=embeddings,
                metadatas=[{"source": filename, "file_hash": file_hash} for _ in chunks],
            )
            print(f"Loaded {filename}: {len(chunks)} chunks")

    # Remove files that were deleted from the folder
    metadatas = collection.get()["metadatas"] or []
    for source in {str(m["source"]) for m in metadatas} - seen:
        collection.delete(where={"source": source})
        print(f"Removed {source}")


def search_knowledge(question, n_results=3):
    if collection.count() == 0:
        return []

    question_embedding = get_embedding("search_query: " + question)
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(n_results, collection.count()),
    )
    documents = results["documents"]
    return documents[0] if documents else []


if __name__ == "__main__":
    load_knowledge()
    print(search_knowledge(input("Question: ")))
