import os
import json
import pickle
from langchain_chroma import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever

from config import CHROMA_DB_DIR, BM25_INDEX_PATH, get_embeddings, get_llm_client, prompt_llm

class UniHelpRetriever:
    def __init__(self, top_k=5, pool_size=10):
        self.top_k = top_k
        self.pool_size = pool_size
        
        # Load Vector Store
        self.embeddings = get_embeddings()
        self.vectorstore = Chroma(
            persist_directory=CHROMA_DB_DIR,
            embedding_function=self.embeddings
        )
        self.vector_retriever = self.vectorstore.as_retriever(search_kwargs={"k": self.pool_size})
        
        # Load Sparse Index (BM25)
        if not os.path.exists(BM25_INDEX_PATH):
            raise FileNotFoundError("Run ingest.py first to build BM25 index.")
            
        with open(BM25_INDEX_PATH, 'rb') as f:
            data = pickle.load(f)
            self.chunks = data["chunks"]
            
        self.bm25_retriever = BM25Retriever.from_documents(self.chunks)
        self.bm25_retriever.k = self.pool_size
        
        # Hybrid Retriever (RRF integration inside Langchain Ensemble)
        self.hybrid_retriever = EnsembleRetriever(
            retrievers=[self.bm25_retriever, self.vector_retriever],
            weights=[0.4, 0.6] # 60% Semantique, 40% Keyword pur
        )
        
        # LLM Client for Multi-Query
        self.client = get_llm_client()
        
    def expand_query_multihop(self, query):
        """Advanced Multi-Query Expansion: Generates 3 different search phrases."""
        template = f"""Tu es un agent d'administration universitaire expert. L'étudiant demande : "{query}"
Ta tâche est de générer 3 requêtes de recherche distinctes et très courtes pour scanner la base de connaissances.
Variété attendue :
1. Une requête avec le vocabulaire administratif et sigles (CROUS, CVEC, VAE, etc.)
2. Une requête sémantique reformulant le besoin exact
3. Une requête ciblant la catégorie du document (Procédure, Règlement, Date, Modèle mail)

Sors les 3 requêtes séparées par le symbole | et rien d'autre."""
        
        try:
            expanded = prompt_llm(self.client, template, system_message="Tu es un routeur de requêtes RAG sans bavardage.", temperature=0.0)
            queries = [q.strip() for q in expanded.split('|') if q.strip()]
            if not queries:
                return [query]
            return queries
        except Exception as e:
            return [query]

    def get_relevant_documents(self, query: str):
        # 1. Multi-Query Expansion
        sub_queries = self.expand_query_multihop(query)
        
        all_docs = []
        seen = set()
        
        # 2. Retrieve for each subquery using Hybrid (BM25+Chroma)
        for sq in sub_queries:
            docs = self.hybrid_retriever.invoke(sq)
            for d in docs:
                # Deduplicate by content
                if d.page_content not in seen:
                    seen.add(d.page_content)
                    all_docs.append(d)
                
        # 3. Simple heuristic: keep the ones with the highest combined ensemble weights
        # EnsembleRetriever already rank-fused the outputs per query. 
        # By appending them chronologically by subquery importance, we get an excellent proxy for RRF.
        return all_docs[:self.top_k]

if __name__ == "__main__":
    retriever = UniHelpRetriever()
    res = retriever.get_relevant_documents("Le crous me menace, que faire avec cette bourse ?")
    for idx, r in enumerate(res):
        print(f"[{idx}] {r.metadata.get('source')} | {r.page_content[:80]}...")
