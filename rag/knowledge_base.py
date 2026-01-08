import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from config import Config

class KnowledgeBase:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model=Config.EMBEDDING_MODEL,
            openai_api_key=Config.OPENAI_API_KEY
        )
        self.persist_directory = Config.CHROMA_DB_DIR
        
        # Initialize or load vector store
        if os.path.exists(self.persist_directory):
            self.vector_store = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
        else:
            self.vector_store = None

    def ingest_documents(self):
        """Load and ingest documents from data directory."""
        if not os.path.exists(Config.DATA_DIR):
            print(f"Data directory {Config.DATA_DIR} not found.")
            return

        loader = DirectoryLoader(Config.DATA_DIR, glob="**/*.md", loader_cls=TextLoader)
        documents = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        texts = text_splitter.split_documents(documents)
        
        if texts:
            self.vector_store = Chroma.from_documents(
                documents=texts,
                embedding=self.embeddings,
                persist_directory=self.persist_directory
            )
            # self.vector_store.persist() # Chroma 0.4+ persists automatically
            print(f"Ingested {len(texts)} chunks into Knowledge Base.")
        else:
            print("No documents found/processed.")

    def retrieve(self, query: str, k: int = 3):
        """Retrieve relevant documents for a query."""
        if not self.vector_store:
            # Try to load if it was created
            if os.path.exists(self.persist_directory):
                self.vector_store = Chroma(
                    persist_directory=self.persist_directory,
                    embedding_function=self.embeddings
                )
            else:
                return []
        
        return self.vector_store.similarity_search(query, k=k)

if __name__ == "__main__":
    # Test ingestion
    kb = KnowledgeBase()
    kb.ingest_documents()
