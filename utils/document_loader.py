"""
Document loading and RAG retriever setup.
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from models.embeddings import get_embeddings
from config.config import CHUNK_SIZE, CHUNK_OVERLAP

def get_retriever(file_path, k=4):
    """
    Load a PDF, split it into chunks, create a FAISS vector store, and return a retriever.
    
    Args:
        file_path (str): Path to the PDF file to load.
        k (int, optional): Number of documents to retrieve. Defaults to 4.
    
    Returns:
        VectorStoreRetriever: A retriever object for querying the document.
    
    Raises:
        FileNotFoundError: If the PDF file doesn't exist.
        Exception: If there's an error processing the PDF.
    """
    try:
        # Load PDF
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        
        if not documents:
            raise ValueError(f"No content found in PDF: {file_path}")
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.split_documents(documents)
        
        # Create embeddings and vector store
        embeddings = get_embeddings()
        vectorstore = FAISS.from_documents(chunks, embeddings)
        
        # Return retriever
        retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )
        
        return retriever
    
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    except Exception as e:
        raise Exception(f"Error processing PDF: {str(e)}")
