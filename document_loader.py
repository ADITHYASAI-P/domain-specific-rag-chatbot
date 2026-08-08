from pypdf import PdfReader


def load_pdf(file_path):
    documents = []

    reader = PdfReader(file_path)

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            documents.append({
                "text": text.strip(),
                "metadata": {
                    "source": file_path,
                    "page": page_number
                }
            })

    return documents