import ollama

FALLBACK_RESPONSE = "I could not find this information in the provided dataset."


def build_context_block(relevant_matches):
    blocks = []
    for item in relevant_matches:
        meta = item.get("metadata", {})
        question = str(meta.get("question", "")).strip()
        answer = str(meta.get("answer", "")).strip()
        row_id = meta.get("row_id", "")
        source_file = meta.get("source_file", "faq_data_cleaned.csv")

        blocks.append(
            f"[Record row_id={row_id} | source={source_file}]\n"
            f"Question: {question}\n"
            f"Answer: {answer}"
        )
    return "\n\n---\n\n".join(blocks)


def generate_answer(question, relevant_matches, model_name="llama3.2"):
    clean_question = str(question).strip()
    if not clean_question or not relevant_matches:
        return FALLBACK_RESPONSE

    context_block = build_context_block(relevant_matches)

    system_prompt = (
        "You are a helpful FAQ assistant for Saint Mary's University. "
        "Follow these rules strictly:\n"
        "1. Answer ONLY using the provided retrieved context.\n"
        "2. Do NOT use outside or general knowledge.\n"
        "3. Do NOT assume, extrapolate, or invent missing information.\n"
        f'4. If the answer cannot be clearly found in the provided context, respond with ONLY: "{FALLBACK_RESPONSE}"'
    )

    user_prompt = (
        f"Retrieved FAQ Context:\n{context_block}\n\n"
        f"User Question:\n{clean_question}\n\n"
        "Provide a clear, accurate answer based strictly on the retrieved FAQ context above."
    )

    try:
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            options={"temperature": 0.0},
        )
        content = response.get("message", {}).get("content", "")
        answer = str(content).strip()

        if not answer or FALLBACK_RESPONSE.lower() in answer.lower():
            return FALLBACK_RESPONSE
        return answer
    except Exception:
        return FALLBACK_RESPONSE
