from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag.loader import load_documents

def split_documents():
    documents = load_documents()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    return chunks


if __name__ == "__main__":
    chunks = split_documents()

    for chunk in chunks[:3]:
        print("\n--- CHUNK ---")
        print(chunk.page_content)