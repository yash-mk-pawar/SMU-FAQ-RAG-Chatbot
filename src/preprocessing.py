import pandas as pd


def create_faq_docs(df):
    docs = []

    for _, row in df.iterrows():
        row_id = int(row["row_id"])
        source_file = str(row["source_file"])
        question = str(row["question"]).strip()
        answer = str(row["answer"]).strip()

        docs.append(
            {
                "doc_id": f"faq_{row_id}",
                "text": f"Question: {question} Answer: {answer}",
                "metadata": {
                    "row_id": row_id,
                    "source_file": source_file,
                    "question": question,
                    "answer": answer,
                },
            }
        )

    return docs
