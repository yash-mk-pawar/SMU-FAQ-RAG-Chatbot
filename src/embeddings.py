from sentence_transformers import SentenceTransformer


def load_embedding_model(model_name="all-MiniLM-L6-v2"):
    return SentenceTransformer(model_name, local_files_only=True)


def generate_doc_embeddings(docs, model, batch_size=32):
    texts = [doc["text"] for doc in docs]
    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    doc_map = {}
    records = []

    for idx, doc in enumerate(docs):
        vector = embeddings[idx]
        doc_id = doc["doc_id"]
        doc_map[doc_id] = {
            "index": idx,
            "text": doc["text"],
            "metadata": doc["metadata"],
            "embedding": vector,
        }
        records.append({
            "index": idx,
            "doc_id": doc_id,
            "text": doc["text"],
            "metadata": doc["metadata"],
            "embedding": vector,
        })

    return {
        "embeddings": embeddings,
        "doc_map": doc_map,
        "records": records,
    }


def embed_query(query_text, model):
    query_embedding = model.encode(
        [query_text],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return query_embedding[0]
