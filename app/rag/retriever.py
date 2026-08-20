from langchain_chroma import Chroma

from app.rag.embeddings import get_embeddings

def get_retriever():
    embeddings = get_embeddings()

    vectorstore = Chroma(
        persist_directory="data/chroma",
        embedding_function=embeddings
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever


if __name__ == "__main__":
    retriever = get_retriever()

    query = "What is your refund policy?"

    results = retriever.invoke(query)

    for result in results:
        print("\n--- RESULT ---")
        print(result.page_content)