def distance_to_similarity(distance):
    score = 1.0 - float(distance)
    if score < 0.0:
        return 0.0
    if score > 1.0:
        return 1.0
    return score


def retrieve_relevant_faqs(
    question,
    collection,
    embedding_model,
    embed_query_fn,
    top_k=3,
    similarity_threshold=0.35,
):
    clean_question = str(question).strip()
    if not clean_question:
        return {
            "question": clean_question,
            "matches": [],
            "relevant_matches": [],
            "is_relevant": False,
        }

    query_vector = embed_query_fn(clean_question, embedding_model).tolist()
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )

    ids = results.get("ids", [[]])[0]
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    matches = []
    relevant_matches = []

    for rank, (doc_id, doc_text, meta, dist) in enumerate(
        zip(ids, documents, metadatas, distances), start=1
    ):
        similarity = distance_to_similarity(dist)
        is_above_threshold = similarity >= similarity_threshold
        item = {
            "rank": rank,
            "doc_id": doc_id,
            "text": doc_text,
            "metadata": meta,
            "distance": float(dist),
            "similarity": similarity,
            "is_relevant": is_above_threshold,
        }
        matches.append(item)
        if is_above_threshold:
            relevant_matches.append(item)

    return {
        "question": clean_question,
        "matches": matches,
        "relevant_matches": relevant_matches,
        "is_relevant": len(relevant_matches) > 0,
    }
