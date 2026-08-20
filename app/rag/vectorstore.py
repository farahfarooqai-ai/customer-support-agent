from langchain_chroma import Chroma

from app.rag.embeddings import get_embeddings
from app.rag.splitter import split_documents


def create_vectorstore():
    chunks = split_documents()
    embeddings = get_embeddings()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="data/chroma"
    )

    print("Documents stored in Chroma")

    return vectorstore


if __name__ == "__main__":
    create_vectorstore()