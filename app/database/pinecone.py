import os
from pinecone import Pinecone

def get_pc_client():
    return Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

def get_index():
    pc = get_pc_client()
    return pc.Index(os.getenv("PINECONE_INDEX_KEY"))
