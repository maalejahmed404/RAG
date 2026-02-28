import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("API_KEY", "0480c8df-a6dc-479d-bbdb-8078edc15b92/maalejahmed84/financial-llm-training-project")
BASE_URL = os.getenv("BASE_URL", "https://lightning.ai/api/v1/")
LLM_MODEL = os.getenv("LLM_MODEL", "lightning-ai/llama-3.3-70b")
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "intfloat/multilingual-e5-small")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
BM25_INDEX_PATH = os.path.join(os.path.dirname(__file__), "bm25_index.pkl")

def get_llm_client():
    return OpenAI(base_url=BASE_URL, api_key=API_KEY)

def get_embeddings():
    import torch
    torch.set_num_threads(1)
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME, 
        model_kwargs={'device': 'cpu'}
    )

def prompt_llm(client, prompt_text, system_message="You are a helpful assistant.", temperature=0.0):
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": prompt_text}
        ],
        temperature=temperature
    )
    return response.choices[0].message.content
