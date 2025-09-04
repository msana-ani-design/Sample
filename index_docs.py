from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import requests
import os
from pinecone import Pinecone, ServerlessSpec
from sentence_transformers import SentenceTransformer

# === CONFIGURATION ===
CONFLUENCE_API_TOKEN = "ATATT3xFfGF05OxeowyP9u3HPfTZlV8vCRCR7LqXSPbS4gQk2eWTjoXzebSxYavaFnaYMen97HatN5_8-V8ohjR7YK_Ea5kt_dbR_8zQ30LRRlcBTyEcyg3Lyg70UIzWJ9Q3rBvDqaRkzCbu4JR9inbhKTQxIzE539IYbfwG0Yub0qDQGeUOAPA=C29F5ED1"
CONFLUENCE_BASE_URL = "https://icm-jira.atlassian.net/wiki"
SPACE_KEY = "PS"

PINECONE_API_KEY = "pcsk_jRaU9_DZ2pvitV7VR1ZxA8YxRLoR9uA9bcwxThTCBCPoUL98kTdkpct1g7F7V4xieuHzb"
PINECONE_ENV = "gcp-starter"
PINECONE_INDEX_NAME = "confluence-bot-fxa9us5"

OPENAI_API_KEY = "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"

# === INIT ===
app = FastAPI()
model = SentenceTransformer("intfloat/e5-base-v2")
pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)


# === MODELS ===
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    results: List[str]


# === ROUTES ===
@app.get("/")
def root():
    return {"message": "Confluence ChatBot API running!"}


@app.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    query_embedding = model.encode(request.query).tolist()
    results = index.query(vector=query_embedding, top_k=5, include_metadata=True)
    docs = [match['metadata']['text'] for match in results['matches']]
    return QueryResponse(results=docs)


@app.get("/confluence/fetch")
def fetch_confluence_pages():
    url = f"{CONFLUENCE_BASE_URL}/rest/api/space/{SPACE_KEY}/content/page?limit=10"
    headers = {
        "Authorization": f"Bearer {CONFLUENCE_API_TOKEN}",
        "Content-Type": "application/json"
    }

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Failed to fetch from Confluence")

    data = response.json()
    page_titles = [page['title'] for page in data.get('results', [])]
    return {"pages": page_titles}
