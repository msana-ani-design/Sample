Confluence-Powered Chatbot
This project is a chatbot that uses information from a Confluence space to answer user questions. It leverages a Retrieval-Augmented Generation (RAG) architecture, using vector embeddings and a vector database (Pinecone) to find relevant documents and then generating a response with a large language model.

Features
Data Ingestion Fetches pages from a specified Confluence space.

Text Chunking Splits the Confluence page content into manageable chunks for processing.

Vector Embedding Creates vector representations of the text chunks using a sentence transformer model.

Vector Database Stores the embeddings in a Pinecone index for efficient semantic search.

Chat API Exposes an API endpoint to receive user queries and generate grounded responses.

Frontend Provides a simple web interface to interact with the chatbot.

Prerequisites
Before you begin, ensure you have the following installed

Python 3.8+

pip (Python package installer)

You will also need API keys and access to the following services

Confluence API Token For fetching pages from your Confluence space.

Pinecone API Key For managing your vector database index.

OpenAI API Key or Gemini API Key For generating text embeddings and chatbot responses. The ingest.py and ingest_confluence.py scripts use OpenAI, while main.py and index_docs.py use Gemini and a Sentence Transformer model.

Setup Instructions
1. Install Dependencies
It's highly recommended to use a virtual environment.

python -m venv venv
source venvbinactivate   # On macOSLinux
# or `venvScriptsactivate` on Windows
pip install -r requirements.txt

You can create a requirements.txt file from the imported libraries

fastapi

uvicorn (needed to run the FastAPI app)

pydantic

requests

python-dotenv

tqdm

pinecone-client

sentence-transformers

openai

2. Configure Environment Variables
Create a file named .env in the root directory of the project and populate it with your credentials and configuration details.

# Confluence Configuration
CONFLUENCE_BASE_URL=YOUR_CONFLUENCE_URL
CONFLUENCE_SPACE_KEY=YOUR_SPACE_KEY
CONFLUENCE_EMAIL=YOUR_EMAIL
CONFLUENCE_API_KEY=YOUR_CONFLUENCE_API_KEY

# Pinecone Configuration
PINECONE_API_KEY=YOUR_PINECONE_API_KEY
PINECONE_INDEX_NAME=YOUR_INDEX_NAME

# OpenAI API Key (used by ingestion scripts)
OPENAI_API_KEY=YOUR_OPENAI_API_KEY

# Gemini API Key (used by main API)
# Note The provided `main.py` has this key hard-coded, but for security,
# it's best to use an environment variable.
# GEMINI_API_KEY=YOUR_GEMINI_API_KEY

3. Run the Application
The project requires two main steps data ingestion and running the API server.

Step A Ingest Confluence Data
This step fetches the data from Confluence and populates your Pinecone index.

# Use the ingest_confluence.py script
python ingest_confluence.py

Note You must run this command before starting the server. This may take a few minutes depending on the number of pages in your Confluence space.

Step B Start the API Server
The server provides the backend logic for the chatbot. You can choose to run index_docs.py or main.py depending on your needs. The index_docs.py file seems to contain the more complete RAG logic.

# To run the API server using index_docs.py
uvicorn index_docsapp --reload

This will start the server on http127.0.0.18000.

Step C Use the Frontend
Once the server is running, simply open the index.html file in your web browser. The frontend will automatically connect to the API server running on your machine.