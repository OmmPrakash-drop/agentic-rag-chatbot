import streamlit as st
from agent import AgenticDocQA
import os

st.set_page_config(page_title="Agentic Doc Q&A", page_icon="🤖")
st.title("🤖 Agentic Document Q&A (RAG)")
st.write("Upload PDF or text documents and ask questions. Answers come from your documents with source citations.")

agent = AgenticDocQA()

# Sidebar: document upload
st.sidebar.header("📄 Document Upload")
uploaded_files = st.sidebar.file_uploader(
    "Upload PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    file_paths = []
    for uf in uploaded_files:
        path = os.path.join("data", uf.name)
        os.makedirs("data", exist_ok=True)
        with open(path, "wb") as f:
            f.write(uf.getbuffer())
        file_paths.append(path)

    if st.sidebar.button("Ingest Documents"):
        with st.spinner("Processing documents..."):
            try:
                count = agent.ingest_documents(file_paths)
                st.sidebar.success(f"Ingested {count} chunks from {len(file_paths)} files.")
                st.session_state.index_ready = True
            except Exception as e:
                st.sidebar.error(f"Error: {e}")

# Main: chat
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your documents"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = agent.query_agent(prompt)
                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    with st.expander("📚 View Sources"):
                        for s in sources:
                            st.write(f"- {os.path.basename(s['source'])}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })
            except Exception as e:
                st.error(f"Error: {e}")
