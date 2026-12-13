import streamlit as st
from src import chatbot

st.set_page_config(
    page_title="SMU FAQ RAG Chatbot",
    page_icon="🎓",
    layout="centered",
)


@st.cache_resource(show_spinner="Loading FAQ embeddings, ChromaDB index, and model...")
def load_rag_pipeline():
    return chatbot.initialize_rag_pipeline(
        csv_path="data/faq_data_cleaned.csv",
        persist_dir="chroma_db",
        collection_name="smu_faq_collection",
        embedding_model_name="all-MiniLM-L6-v2",
    )


def render_sources(sources):
    if not sources:
        return
    with st.expander("View Retrieved FAQ Sources"):
        for src in sources:
            st.markdown(
                f"**Row {src['row_id']}** (`{src['source_file']}` | Similarity: `{src['similarity']}`)"
            )
            st.markdown(f"- **Dataset Question:** {src['question']}")
            st.markdown(f"- **Dataset Answer:** {src['answer']}")


st.title("Saint Mary's University FAQ Chatbot")
st.write(
    "Ask questions about Saint Mary's University using grounded retrieval over the "
    "cleaned FAQ dataset (`faq_data_cleaned.csv`) with Sentence Transformers, ChromaDB, "
    "and a local Ollama model."
)

with st.sidebar:
    st.header("Chat & Retrieval Options")
    top_k = st.slider("Top-K Retrieved Records", min_value=1, max_value=5, value=3)
    similarity_threshold = st.slider(
        "Similarity Threshold",
        min_value=0.10,
        max_value=0.80,
        value=0.35,
        step=0.05,
    )
    llm_model = st.text_input("Ollama Model Name", value="llama3.2")
    show_sources = st.checkbox("Show retrieved sources", value=True)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

try:
    pipeline = load_rag_pipeline()
except Exception as exc:
    st.error(
        "Could not initialize the FAQ chatbot pipeline. Check that `data/faq_data_cleaned.csv`, "
        "`chroma_db/`, and required packages are available."
    )
    st.caption(f"Details: {exc}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and show_sources:
            render_sources(message.get("sources", []))

prompt = st.chat_input("Ask a question about Saint Mary's University...")

if prompt:
    clean_prompt = prompt.strip()
    st.session_state.messages.append({"role": "user", "content": clean_prompt})
    with st.chat_message("user"):
        st.markdown(clean_prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching dataset and generating response..."):
                result = chatbot.ask_chatbot(
                    question=clean_prompt,
                    collection=pipeline["collection"],
                    embedding_model=pipeline["embedding_model"],
                    llm_model=llm_model.strip() or "llama3.2",
                    top_k=top_k,
                    similarity_threshold=similarity_threshold,
                )

            answer = result["answer"]
            sources = result["sources"]
            st.markdown(answer)
            if show_sources and sources:
                render_sources(sources)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                }
            )
        except Exception as exc:
            error_msg = (
                "Something went wrong while retrieving FAQs or contacting Ollama. "
                "Make sure the Ollama service is running and try again."
            )
            st.error(error_msg)
            st.caption(f"Details: {exc}")
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_msg,
                    "sources": [],
                }
            )
