import streamlit as st
import tempfile
import os

from rag_pipeline import RAGPipeline


st.set_page_config(
    page_title="Domain RAG Chatbot",
    page_icon="📚",
    layout="wide"
)


st.title("📚 Domain-Specific RAG Chatbot")

st.write(
    "Upload PDF documents and ask questions "
    "based on their content."
)


if "rag" not in st.session_state:

    st.session_state.rag = RAGPipeline()


if "processed" not in st.session_state:

    st.session_state.processed = False


if "messages" not in st.session_state:

    st.session_state.messages = []


# Sidebar

with st.sidebar:

    st.header("Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )


    if st.button("Process Documents"):

        if not uploaded_files:

            st.warning(
                "Please upload at least one PDF."
            )

        else:

            temp_paths = []

            for uploaded_file in uploaded_files:

                temp_file = tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                )

                temp_file.write(
                    uploaded_file.read()
                )

                temp_file.close()

                temp_paths.append(
                    temp_file.name
                )


            with st.spinner(
                "Processing documents..."
            ):

                chunk_count = (
                    st.session_state.rag
                    .process_documents(
                        temp_paths
                    )
                )


            for path in temp_paths:

                os.unlink(path)


            st.session_state.processed = True

            st.success(
                f"Processed {chunk_count} chunks."
            )


    if st.button("Clear Chat"):

        st.session_state.messages = []

        st.rerun()


# Display chat history

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# Chat input

question = st.chat_input(
    "Ask a question about your documents..."
)


if question:

    if not st.session_state.processed:

        st.warning(
            "Please upload and process documents first."
        )

    else:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )


        with st.chat_message("user"):

            st.markdown(question)


        with st.chat_message("assistant"):

            with st.spinner(
                "Searching documents..."
            ):

                answer, results = (
                    st.session_state.rag
                    .ask(question)
                )


            st.markdown(answer)


            st.markdown(
                "### 📄 Sources"
            )


            seen_sources = set()


            for result in results:

                source = os.path.basename(
                    result["metadata"]["source"]
                )

                page = result["metadata"]["page"]

                key = (
                    source,
                    page
                )

                if key not in seen_sources:

                    st.write(
                        f"📄 {source} — Page {page}"
                    )

                    seen_sources.add(key)


            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )