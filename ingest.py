import os
import glob
import pickle
from langchain.text_splitter import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from rank_bm25 import BM25Okapi
from config import DATA_DIR, CHROMA_DB_DIR, BM25_INDEX_PATH, get_embeddings
from tqdm import tqdm

def get_markdown_files():
    return glob.glob(os.path.join(DATA_DIR, "*.md"))

def process_documents():
    markdown_files = get_markdown_files()
    
    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    
    # Text splitter for chunks that are too long even after markdown semantic splitting
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    
    all_chunks = []
    
    print(f"Processing {len(markdown_files)} files...")
    for filename in tqdm(markdown_files):
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
        
        # Split by semantic markdown headers
        md_chunks = markdown_splitter.split_text(text)
        
        # Add source filename to metadata
        base_name = os.path.basename(filename)
        for chunk in md_chunks:
            chunk.metadata['source'] = base_name
            # Basic categorization based on filename (for metadata tagging)
            if "faq" in base_name.lower():
                chunk.metadata['category'] = 'FAQ'
            elif "procedure" in base_name.lower():
                chunk.metadata['category'] = 'Procedure'
            elif "email" in base_name.lower() or "modele" in base_name.lower():
                chunk.metadata['category'] = 'Template'
            else:
                chunk.metadata['category'] = 'General Policy'

        # Further split if a section is too long
        final_chunks = text_splitter.split_documents(md_chunks)
        all_chunks.extend(final_chunks)
        
    print(f"Generated {len(all_chunks)} semantic chunks.")
    return all_chunks

def build_vector_store(chunks):
    print("Building Vector Store (ChromaDB) with local embeddings...")
    embeddings = get_embeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR
    )
    print("Vector Store successfully built and persisted.")
    return vectorstore

def build_bm25_index(chunks):
    print("Building BM25 Sparse Index...")
    # Tokenize the documents for BM25
    tokenized_corpus = [doc.page_content.lower().split(" ") for doc in chunks]
    bm25 = BM25Okapi(tokenized_corpus)
    
    # Save the BM25 model and the chunks so we can retrieve them later
    with open(BM25_INDEX_PATH, 'wb') as f:
        pickle.dump({"bm25": bm25, "chunks": chunks}, f)
    print("BM25 Index successfully saved.")

if __name__ == "__main__":
    if not os.path.exists(DATA_DIR):
        print(f"Data directory {DATA_DIR} not found.")
        exit(1)
        
    chunks = process_documents()
    build_vector_store(chunks)
    build_bm25_index(chunks)
    print("Ingestion pipeline complete.")
