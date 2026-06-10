import argparse
import hashlib
import uuid
from pathlib import Path

from qdrant_client.models import PointStruct

from app.ingestion.loader import load_documents_from_folder
from app.ingestion.cleaner import clean_text
from app.ingestion.chunker import chunk_text
from app.ingestion.embedder import LocalEmbedder
from app.ingestion.vector_store import QdrantVectorStore


def generate_document_id(file_path: str) -> str:
    return hashlib.md5(file_path.encode("utf-8")).hexdigest()


def ingest_folder(folder_path: str, reindex: bool = False):
    print(f"Loading documents from: {folder_path}")

    documents = load_documents_from_folder(folder_path)

    if not documents:
        print("No supported documents found.")
        return

    embedder = LocalEmbedder()
    vector_size = embedder.get_dimension()

    vector_store = QdrantVectorStore(vector_size=vector_size)
    vector_store.create_collection_if_not_exists()

    total_chunks = 0

    for document in documents:
        filename = document["filename"]
        file_path = document["file_path"]
        file_type = document["file_type"]
        raw_text = document["text"]

        document_id = generate_document_id(file_path)

        print(f"\nProcessing: {filename}")

        if reindex:
            print(f"Deleting old chunks for document_id={document_id}")
            vector_store.delete_by_document_id(document_id)

        cleaned_text = clean_text(raw_text)
        chunks = chunk_text(cleaned_text)

        if not chunks:
            print(f"No chunks generated for {filename}")
            continue

        embeddings = embedder.embed_texts(chunks)

        points = []

        for index, chunk in enumerate(chunks):
            point_id = str(uuid.uuid4())

            payload = {
                "document_id": document_id,
                "source_file": filename,
                "file_path": file_path,
                "file_type": file_type,
                "chunk_index": index,
                "text": chunk,
            }

            point = PointStruct(
                id=point_id,
                vector=embeddings[index],
                payload=payload,
            )

            points.append(point)

        vector_store.upsert_chunks(points)

        print(f"Inserted {len(points)} chunks from {filename}")
        total_chunks += len(points)

    print(f"\nDone. Total inserted chunks: {total_chunks}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest documents into Qdrant")

    parser.add_argument(
        "--path",
        type=str,
        default="data/raw",
        help="Folder path containing documents",
    )

    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Delete old chunks from the same document before inserting",
    )

    args = parser.parse_args()

    ingest_folder(folder_path=args.path, reindex=args.reindex)