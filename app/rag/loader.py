from langchain_community.document_loaders import DirectoryLoader, TextLoader


def load_documents():
    loader = DirectoryLoader(
        "data/knowledge",
        glob="*.txt",
        loader_cls=TextLoader
    )

    documents = loader.load()

    print(f"Loaded {len(documents)} documents")

    return documents


if __name__ == "__main__":
    documents = load_documents()

    for doc in documents:
        print(doc.metadata["source"])