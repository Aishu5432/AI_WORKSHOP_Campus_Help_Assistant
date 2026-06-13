from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vector_db():

    docs = []

    for file in os.listdir("documents"):

        path = os.path.join(
            "documents",
            file
        )

        loader = TextLoader(path)

        docs.extend(
            loader.load()
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.split_documents(
        docs
    )

    db = Chroma.from_documents(
        split_docs,
        embeddings,
        persist_directory="chroma_db"
    )

    return db

def retrieve_docs(query):

    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    docs = db.similarity_search(
        query,
        k=3
    )

    return docs