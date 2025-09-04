import os
import requests
from dotenv import load_dotenv
from tqdm import tqdm
from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI

# Load environment variables
load_dotenv()

# Config
CONFLUENCE_EMAIL = os.getenv("CONFLUENCE_EMAIL")
CONFLUENCE_API_KEY = os.getenv("CONFLUENCE_API_KEY")
CONFLUENCE_SPACE_KEY = os.getenv("CONFLUENCE_SPACE_KEY")
CONFLUENCE_BASE_URL = os.getenv("CONFLUENCE_BASE_URL")

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
PINECONE_INDEX_HOST = os.getenv("PINECONE_INDEX_HOST")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize clients
pc = Pinecone(api_key=PINECONE_API_KEY)
openai_client = OpenAI(api_key=OPENAI_API_KEY)

index = pc.Index(name=PINECONE_INDEX_NAME, host=PINECONE_INDEX_HOST)

# Get all Confluence pages from a space
def get_confluence_pages():
    print("🔍 Fetching pages from Confluence...")
    headers = {
        "Authorization": f"Bearer {CONFLUENCE_API_KEY}",
        "Content-Type": "application/json"
    }

    url = f"{CONFLUENCE_BASE_URL}/rest/api/content?spaceKey={CONFLUENCE_SPACE_KEY}&limit=50&expand=body.storage"
    response = requests.get(url, headers=headers)
    results = response.json()

    if "results" not in results:
        print("⚠️ No results found. Response:")
        print(results)
        return []

    pages = []
    for page in results["results"]:
        title = page["title"]
        content = page["body"]["storage"]["value"]
        pages.append({"title": title, "content": content})
    print(f"📄 Retrieved {len(pages)} pages.")
    return pages

# Basic text cleaner
def clean_html(raw_html):
    import re
    clean = re.compile('<.*?>')
    return re.sub(clean, '', raw_html)

# Chunk text
def chunk_text(text, max_tokens=300):
    sentences = text.split('. ')
    chunks = []
    chunk = ""
    for sentence in sentences:
        if len((chunk + sentence).split()) > max_tokens:
            chunks.append(chunk.strip())
            chunk = sentence
        else:
            chunk += " " + sentence
    if chunk:
        chunks.append(chunk.strip())
    return chunks

# Embed & upsert to Pinecone
def embed_and_upsert(chunks):
    print("🔗 Generating embeddings & uploading to Pinecone...")
    for i, chunk in enumerate(tqdm(chunks)):
        response = openai_client.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )
        embedding = response.data[0].embedding
        index.upsert(vectors=[{
            "id": f"chunk-{i}",
            "values": embedding,
            "metadata": {"text": chunk}
        }])

def main():
    pages = get_confluence_pages()
    if not pages:
        print("❌ No pages retrieved from Confluence. Exiting.")
        return

    all_chunks = []
    for page in pages:
        clean = clean_html(page["content"])
        chunks = chunk_text(clean)
        all_chunks.extend(chunks)

    print(f"✂️ Extracted {len(all_chunks)} text chunks.")
    embed_and_upsert(all_chunks)
    print("✅ Embedding complete and uploaded to Pinecone.")

if __name__ == "__main__":
    main()
