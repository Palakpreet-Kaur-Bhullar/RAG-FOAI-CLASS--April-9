import os
from langchain_community.document_loaders import DirectoryLoader,TextLoader


def load_documents(doc_path="docs"):
    """Loading documents here"""
    print(f"Loadings documents of {doc_path} directory")

    #If directory doesnt exist
    if not os.path.exists(doc_path):
        raise FileNotFoundError(f"The {doc_path} folder doesnt exist")

    #If files dont exist
    loader = DirectoryLoader(
        doc_path,
        glob="**/*.txt",
        loader_cls = TextLoader
    )

    documents= loader.load()

    if(len(documents)) == 0:
        raise ValueError(f"No txt files exist in {doc_path} folder")

    for i,doc in enumerate(doc):
        print(f" --- Document {i+1} --- ")
        print(f" Source: {doc.metadata['source']}")
        print(f" Length: {len(doc.page_content)}")
        print(f" Source: {doc.page_content}")


def main():
    print("Ingestion pipeline started...")
    # Loading documents

    #Create chunks

    #Create embeddings

    #Store in vector database

if __name__ == "__main__":
    main()