from src import data_loader
from src import embeddings
from src import llm
from src import preprocessing
from src import retriever
from src import vector_store


def initialize_rag_pipeline(
    csv_path="data/faq_data_cleaned.csv",
    persist_dir="chroma_db",
    collection_name="smu_faq_collection",
    embedding_model_name="all-MiniLM-L6-v2",
):
    embedding_model = embeddings.load_embedding_model(embedding_model_name)
    collection = vector_store.get_faq_collection(
        collection_name=collection_name,
        persist_dir=persist_dir,
        space="cosine",
    )

    if collection.count() == 0:
        df = data_loader.Load_df(csv_path)
        docs = preprocessing.create_faq_docs(df)
        doc_embeddings = embeddings.generate_doc_embeddings(docs, embedding_model)

        records = []
        for idx, doc in enumerate(docs):
            records.append(
                {
                    "index": idx,
                    "doc_id": doc["doc_id"],
                    "text": doc["text"],
                    "metadata": doc["metadata"],
                    "embedding": doc_embeddings[idx],
                }
            )

        vector_store.index_faq_records(collection, records, batch_size=100)

    return {
        "collection": collection,
        "embedding_model": embedding_model,
    }


def ask_chatbot(
    question,
    collection,
    embedding_model,
    llm_model="llama3.2",
    top_k=3,
    similarity_threshold=0.35,
):
    retrieval_result = retriever.retrieve_relevant_faqs(
        question=question,
        collection=collection,
        embedding_model=embedding_model,
        embed_query_fn=embeddings.embed_query,
        top_k=top_k,
        similarity_threshold=similarity_threshold,
    )

    if not retrieval_result["is_relevant"]:
        return {
            "question": retrieval_result["question"],
            "answer": llm.FALLBACK_RESPONSE,
            "sources": [],
            "is_relevant": False,
        }

    answer = llm.generate_answer(
        question=retrieval_result["question"],
        relevant_matches=retrieval_result["relevant_matches"],
        model_name=llm_model,
    )

    sources = []
    if answer != llm.FALLBACK_RESPONSE:
        for item in retrieval_result["relevant_matches"]:
            meta = item["metadata"]
            sources.append(
                {
                    "row_id": meta.get("row_id"),
                    "source_file": meta.get("source_file"),
                    "question": meta.get("question"),
                    "answer": meta.get("answer"),
                    "similarity": round(item["similarity"], 3),
                }
            )

    return {
        "question": retrieval_result["question"],
        "answer": answer,
        "sources": sources,
        "is_relevant": len(sources) > 0,
    }
