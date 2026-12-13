import chromadb


def get_faq_collection(
    collection_name="smu_faq_collection",
    persist_dir="../chroma_db",
    space="cosine",
):
    client = chromadb.PersistentClient(path=persist_dir)
    return client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": space},
    )


def index_faq_records(collection, records, batch_size=100):
    if not records:
        raise ValueError("records cannot be empty")

    for start in range(0, len(records), batch_size):
        batch = records[start:start + batch_size]

        ids = [item["doc_id"] for item in batch]
        embeddings = [item["embedding"].tolist() for item in batch]
        documents = [item["text"] for item in batch]
        metadatas = [
            {
                "row_id": int(item["metadata"]["row_id"]),
                "source_file": str(item["metadata"]["source_file"]),
                "question": str(item["metadata"]["question"]),
                "answer": str(item["metadata"]["answer"]),
            }
            for item in batch
        ]

        collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
        )

    return collection
