"""
Embedding model initialization for document vectorization.
"""

from langchain_huggingface import HuggingFaceEmbeddings

def get_embeddings():
    """
    Initialize and return a HuggingFace embeddings instance.
    This uses a local model, so no API key is required.
    
    Returns:
        HuggingFaceEmbeddings: Initialized embeddings model.
    """
    # Using a lightweight, efficient model for embeddings
    # This runs locally and is completely free
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )
