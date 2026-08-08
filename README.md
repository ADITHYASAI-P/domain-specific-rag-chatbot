````markdown
# Domain-Specific RAG Chatbot for PDF Question Answering

## Project Overview

This project implements a **Domain-Specific Retrieval-Augmented Generation (RAG) Chatbot** that allows users to upload PDF documents and ask questions about their contents using natural language.

The system extracts text from PDF files, divides the content into smaller chunks, converts the chunks into embeddings, and stores them in a FAISS vector database. When a user asks a question, the system retrieves the most relevant document chunks and provides them as context to a Large Language Model (LLM).

The chatbot generates answers based only on the retrieved document context and provides the source document and page number whenever available.

---

## Features

- Upload one or multiple PDF documents
- Extract text from PDF files
- Split documents into smaller chunks
- Generate semantic embeddings
- Store embeddings using FAISS
- Perform similarity-based document retrieval
- Generate answers using an LLM
- Display source document and page number
- Reduce hallucinations using prompt guardrails
- Provide a fallback response when information is unavailable
- Interactive Streamlit chat interface

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pypdf | PDF text extraction |
| LangChain | Text splitting and RAG utilities |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector similarity search |
| Groq | Large Language Model API |
| Streamlit | Web interface |
| python-dotenv | Environment variable management |
| Git/GitHub | Version control |

---

## Project Architecture

The system follows the following RAG pipeline:

```text
                 PDF Documents
                       |
                       v
              PDF Text Extraction
                    (pypdf)
                       |
                       v
                Text Chunking
                  (LangChain)
                       |
                       v
             Embedding Generation
            (Sentence Transformers)
                       |
                       v
                FAISS Vector Store
                       |
                       |
              -------------------
              |                 |
              |                 |
        User Question           |
              |                 |
              v                 |
        Query Embedding         |
              |                 |
              v                 |
        Similarity Search <-----
              |
              v
        Relevant Chunks
              |
              v
        LLM + Retrieved Context
              |
              v
        Grounded Answer
              |
              v
        Source + Page Number
````

---

## Project Structure

```text
domain_rag_chatbot/
│
├── app.py
├── rag_pipeline.py
├── document_loader.py
├── vector_store.py
├── prompt.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── documents/
│   ├── college_handbook.pdf
│   ├── academic_regulations.pdf
│   └── syllabus.pdf
│
├── vector_store/
│
├── tests/
│   └── test_questions.csv
│
└── images/
    ├── home_page.png
    ├── upload_documents.png
    ├── processing.png
    ├── chatbot_answer.png
    ├── source_display.png
    └── unavailable_answer.png
```

---

## Requirements

Make sure Python is installed on your system.

Recommended Python version:

```text
Python 3.11
```

Create a virtual environment:

### Windows

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

---

## Installation

Install the required packages:

```powershell
pip install -r requirements.txt
```

If you do not have a `requirements.txt` file yet, install the main
dependencies using:

```powershell
pip install streamlit pypdf langchain-text-splitters sentence-transformers faiss-cpu groq python-dotenv
```

---

## API Key Configuration

The project uses the Groq API for language model generation.

Create a file named:

```text
.env
```

in the project root directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace:

```text
your_groq_api_key_here
```

with your actual API key.

### Important

Never upload your `.env` file to GitHub.

Make sure `.env` is included in `.gitignore`.

---

## Adding Documents

Place the PDF documents that you want the chatbot to understand inside:

```text
documents/
```

For example:

```text
documents/
├── college_handbook.pdf
├── academic_regulations.pdf
└── syllabus.pdf
```

The chatbot will process the documents and create embeddings for
semantic retrieval.

---

## Running the Application

Activate the virtual environment:

```powershell
.venv\Scripts\activate
```

Run Streamlit:

```powershell
streamlit run app.py
```

The application will open in your browser.

If it does not open automatically, Streamlit will display a local URL
in the terminal.

---

## How to Use

### Step 1: Start the application

Run:

```powershell
streamlit run app.py
```

### Step 2: Upload PDFs

Upload one or more PDF documents using the file uploader.

### Step 3: Process Documents

Click the document processing button.

The system will:

1. Extract text.
2. Split the text into chunks.
3. Generate embeddings.
4. Store embeddings in FAISS.

### Step 4: Ask Questions

Enter a question in the chat interface.

For example:

```text
What is the minimum attendance requirement?
```

### Step 5: View the Answer

The chatbot retrieves relevant document chunks and generates an
answer using the retrieved context.

The source document and page number are also displayed when available.

---

## Sample Questions

The following questions can be used to test the chatbot:

```text
What is the minimum attendance requirement?

What is the leave policy?

What is included in internal assessment?

What are the rules for examination conduct?

What does the library provide?

What are the student conduct rules?

How can students submit grievances?

What support does the placement cell provide?

What are the examination eligibility requirements?

What is the grading system?

What are the internal assessment components?

What is course registration?

What are the credit requirements?

What is the revaluation procedure?

What courses are offered in Semester 1?

What courses are offered in Semester 2?

What topics are covered in Machine Learning?

How many credits does Data Structures have?

What are the programme learning outcomes?

Who is the college principal?
```

The final question is a negative test. If the information is not
available in the documents, the chatbot should return a response such
as:

```text
I could not find this information in the uploaded documents.
```

---

## RAG Pipeline

The project follows these main stages:

### 1. Document Loading

PDF files are read using `pypdf`.

### 2. Text Extraction

Text is extracted from each PDF page.

### 3. Text Chunking

The extracted text is divided into smaller chunks.

The current configuration is approximately:

```text
Chunk Size: 800 characters
Chunk Overlap: 120 characters
```

### 4. Embedding Generation

The project uses:

```text
all-MiniLM-L6-v2
```

to convert text chunks into numerical vectors.

### 5. Vector Storage

FAISS stores the generated embeddings.

### 6. Retrieval

The user's question is converted into an embedding and compared with
the stored document vectors.

The most relevant chunks are retrieved.

### 7. Answer Generation

The retrieved chunks are provided to the language model as context.

The LLM generates an answer based on the retrieved information.

### 8. Source Attribution

The application displays the source document and page number when
available.

---

## Hallucination Prevention

The chatbot uses a prompt guardrail that instructs the language model
to:

* Answer only using retrieved context.
* Avoid outside knowledge.
* Avoid inventing information.
* Return a fallback response when information is unavailable.
* Provide source information when possible.

Example fallback response:

```text
I could not find this information in the uploaded documents.
```

---

## Testing

Testing includes both positive and negative questions.

### Positive Tests

These questions have answers inside the uploaded documents.

Example:

```text
What is the minimum attendance requirement?
```

Expected behavior:

```text
Retrieve relevant content and generate an answer.
```

### Negative Test

Example:

```text
Who is the college principal?
```

If the information is not contained in the uploaded documents, the
system should not invent an answer.

Expected behavior:

```text
I could not find this information in the uploaded documents.
```

---

## Evaluation

The system can be evaluated using:

* Retrieval Accuracy
* Answer Accuracy
* Groundedness
* Source Accuracy
* Response Time

Retrieval accuracy can be calculated using:

```text
Retrieval Accuracy =
Correctly Retrieved Questions / Total Questions × 100
```

Answer accuracy can be calculated using:

```text
Answer Accuracy =
Correct Answers / Total Answerable Questions × 100
```

Actual numerical results should be recorded after running the complete
test set.

---

## Responsible AI

The project follows several responsible AI practices.

### API Key Security

API keys are stored in environment variables and are not included in
source code.

### Privacy

Users should avoid uploading confidential documents without proper
authorization.

### Hallucination Reduction

The model is instructed to answer only from retrieved context.

### Source Transparency

Source document and page information are displayed to help users
verify answers.

### High-Stakes Information

The chatbot should not be treated as an authoritative source for
medical, legal, financial, or other high-stakes decisions without
independent verification.

---

## Limitations

The current system has the following limitations:

* Scanned PDFs may require OCR.
* Poorly formatted PDFs may produce incomplete text extraction.
* Retrieval quality depends on chunking and embedding quality.
* The LLM may occasionally produce imperfect answers.
* The application depends on the availability of the LLM API.
* Large document collections may require more advanced indexing.

---

## Future Enhancements

Possible future improvements include:

* OCR support for scanned PDFs
* Persistent vector databases
* Conversation memory
* User authentication
* Role-based document access
* Multiple document collections
* Document filtering
* Answer feedback
* Automated RAG evaluation
* FastAPI backend
* Docker deployment
* Cloud deployment

---

## Screenshots

Application screenshots can be stored in:

```text
images/
```

Recommended screenshots:

```text
home_page.png
upload_documents.png
processing.png
chatbot_answer.png
source_display.png
unavailable_answer.png
```

These screenshots can also be included in the final project report.

---

## Security

The following files should not be committed to GitHub:

```text
.env
```

Generated vector-store files may also be excluded depending on the
project workflow.

Never expose API keys in:

* Source code
* README files
* Screenshots
* Project reports
* GitHub repositories

---

## License

This project was developed for academic and educational purposes.

---

## Author

**Adithyasai P**

AI/ML Major Project

2026

```
```
