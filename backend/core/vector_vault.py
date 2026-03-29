import chromadb
from chromadb.utils import embedding_functions
import os

class HealthifyVault:
    def __init__(self):
        print("Initializing Air-Gapped Medical Vector Vault...")
        
        # Ensure the data folder exists locally
        os.makedirs("./backend/data", exist_ok=True)
        
        # 1. Initialize local database
        self.chroma_client = chromadb.PersistentClient(path="./backend/data/healthify_db")
        
        # 2. Use a free, lightweight embedding model
        self.embedding_model = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        # 3. Create or open the "DHA Guidelines" collection
        self.collection = self.chroma_client.get_or_create_collection(
            name="dha_guidelines",
            embedding_function=self.embedding_model
        )

    def add_guideline(self, doc_id: str, text: str, metadata: dict):
        self.collection.add(
            ids=[doc_id],
            documents=[text],
            metadatas=[metadata]
        )
        print(f"✅ Protocol Stored: {doc_id}")

    def search_protocol(self, query: str, n_results: int = 1):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results['documents'][0], results['metadatas'][0]

if __name__ == "__main__":
    vault = HealthifyVault()
    
    # Mock DHA Cardiac Protocol
    dha_cardiac_protocol = "For adult patients presenting with severe chest pain, administer Aspirin 300mg immediately, followed by sublingual Nitroglycerin. Metoprolol 50mg is indicated for tachycardia."
    
    print("\n📥 Loading DHA Protocol into Vault...")
    vault.add_guideline(
        doc_id="DHA_CARDIAC_2026_V1",
        text=dha_cardiac_protocol,
        metadata={"source": "Dubai Health Authority", "category": "Cardiology"}
    )
    
    print("\n🔍 AI Agent Searching for protocol: 'severe chest pain'")
    doc, meta = vault.search_protocol("severe chest pain")
    
    print("\n🟢 RETRIEVED MEDICAL GUIDELINE:")
    print(f"Source: {meta[0]['source']}")
    print(f"Guideline: {doc[0]}")
    print("-" * 60)
