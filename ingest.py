import os
import requests
from tqdm import tqdm
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI

# Load .env variables
load_dotenv()

CONFLUENCE_BASE_URL = os.getenv("CONFLUENCE_BASE_URL")
CONFLUENCE_SPACE_KEY = os.getenv("CONFLUENCE_SPACE_KEY")
CONFLUENCE_EMAIL = os.getenv("CONFLUENCE_EMAIL")
CONFLUENCE_API_KEY = os.getenv("CONFLUENCE_API_KEY")

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
PINECONE_INDEX_HOST = "https://confluence-bot-fxa9us5.svc.aped-4627-b74a.pinecone.io"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI
client = OpenAI(api_key=OPENAI_API_KEY)

# Initialize Pinecone
pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)

HEADERS = {
    "Authorization": f"Basic {CONFLUENCE_API_KEY}",
    "Content-Type": "application/json"
}

def get_confluence_pages():
    print("🔍 Fetching pages from Confluence...")
    url = f"{CONFLUENCE_BASE_URL}/rest/api/content"
    params = {
        "spaceKey": CONFLUENCE_SPACE_KEY,
        "expand": "body.storage",
        "limit": 50
    }
    response = requests.get(url, auth=(CONFLUENCE_EMAIL, CONFLUENCE_API_KEY), params=params)
    data = response.json()

    if "results" not in data:
        print("⚠️ Could not fetch any pages.")
        return []

    return data["results"]

def chunk_text(text, max_length=500):
    paragraphs = text.split("\n")
    chunks = []
    current_chunk = ""
    for p in paragraphs:
        if len(current_chunk) + len(p) < max_length:
            current_chunk += p + "\n"
        else:
            chunks.append(current_chunk.strip())
            current_chunk = p + "\n"
    if current_chunk:
        chunks.append(current_chunk.strip())
    return chunks

def embed_and_upsert(chunks):
    print("🔗 Generating embeddings & uploading to Pinecone...")
    for i, chunk in enumerate(tqdm(chunks)):
        try:
            response = client.embeddings.create(
                input=chunk,
                model="text-embedding-ada-002"
            )
            vector = response.data[0].embedding
            index.upsert(vectors=[{
                "id": f"chunk-{i}",
                "values": vector,
                "metadata": {"text": chunk}
            }])
        except Exception as e:
            print(f"❌ Failed chunk {i}: {e}")

def main():
    pages = get_confluence_pages()
    all_chunks = []

    for page in pages:
        content = page["body"]["storage"]["value"]
        text_only = content.replace('<p>', '').replace('</p>', '\n')
        chunks = chunk_text(text_only)
        all_chunks.extend(chunks)

    print(f"✂️ Extracted {len(all_chunks)} text chunks.")
    embed_and_upsert(all_chunks)

if __name__ == "__main__":
    main()
