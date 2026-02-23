import uuid

from config import DATA_PATH
from data_loader.loader import load_pdf_file
from data_loader.splitter import text_split
from embedding.embedding_model import huggingface_embedding
from vectorstore.pinecone_store import initialize_vectorstore


def ingest_medical_data():
    """
    Ingest medical dataset into Pinecone using unique namespace.
    """

    kb_id = str(uuid.uuid4())

    documents = load_pdf_file(DATA_PATH)

    if not documents:
        raise ValueError("No documents found in DATA_PATH")

    chunks = text_split(documents)

    embedding = huggingface_embedding()
    vector_store = initialize_vectorstore(embedding)

    vector_store.add_documents(
        documents=chunks,
        namespace=kb_id
    )

    return {
        "knowledge_base_id": kb_id
    }
    
    
    
    
    
    

