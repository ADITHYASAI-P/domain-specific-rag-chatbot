from document_loader import load_pdf
from vector_store import VectorStore
from prompt import create_prompt

import os

from dotenv import load_dotenv
from groq import Groq

from langchain_text_splitters import RecursiveCharacterTextSplitter


load_dotenv()


class RAGPipeline:

    def __init__(self):

        self.vector_store = VectorStore()

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )


    def process_documents(self, pdf_files):

        all_documents = []

        for pdf_file in pdf_files:

            documents = load_pdf(
                pdf_file
            )

            all_documents.extend(
                documents
            )

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=120
        )

        chunks = []

        for document in all_documents:

            text_chunks = splitter.split_text(
                document["text"]
            )

            for text in text_chunks:

                chunks.append({

                    "text": text,

                    "metadata": document[
                        "metadata"
                    ]

                })

        self.vector_store.create(
            chunks
        )

        return len(chunks)


    def ask(self, question):

        results = self.vector_store.search(
            question,
            top_k=5
        )

        context_parts = []

        for result in results:

            source = result["metadata"]["source"]
            page = result["metadata"]["page"]

            context_parts.append(
                f"""
Source: {source}
Page: {page}

{result["text"]}
"""
            )

        context = "\n\n".join(
            context_parts
        )

        prompt = create_prompt(
            context,
            question
        )

        response = self.client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0
        )

        answer = response.choices[0].message.content

        return answer, results