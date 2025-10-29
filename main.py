from fastapi import FastAPI, HTTPException, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import os
import json
import requests
from bs4 import BeautifulSoup
import numpy as np
import re
import urllib.parse

app = FastAPI(title="Knowledge Base Chatbot")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for documents and simple "embeddings"
documents = []
document_keywords = []  # Simple keyword-based approach instead of embeddings
conversation_history = []

class DocumentURL(BaseModel):
    url: str

class ChatMessage(BaseModel):
    message: str

class DocumentResponse(BaseModel):
    id: int
    content: str
    source: str

# Helper function to extract text from Google Docs
def extract_text_from_google_docs(url: str) -> str:
    try:
        # Convert Google Docs URL to export URL
        if "docs.google.com/document" in url:
            # Extract document ID from URL
            if "/d/" in url:
                doc_id = url.split("/d/")[1].split("/")[0]
                export_url = f"https://docs.google.com/document/d/{doc_id}/export?format=txt"
                
                # Try to get the exported text version
                response = requests.get(export_url, timeout=15)
                if response.status_code == 200:
                    return response.text
        
        # If not a Google Docs URL or export failed, fall back to regular extraction
        return extract_text_from_url(url)
    except Exception as e:
        # Fall back to regular URL extraction if Google Docs processing fails
        try:
            return extract_text_from_url(url)
        except:
            raise HTTPException(status_code=400, detail=f"Error extracting text from URL: {str(e)}")

# Helper function to extract text from webpage
def extract_text_from_url(url: str) -> str:
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, timeout=15, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get text and clean it
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error extracting text from URL: {str(e)}")

# Helper function to split text into chunks
def split_text_into_chunks(text: str, chunk_size: int = 500, overlap: int = 100) -> List[str]:
    chunks = []
    for i in range(0, len(text), chunk_size - overlap):
        chunk = text[i:i + chunk_size]
        if chunk.strip():
            chunks.append(chunk)
    return chunks

# Helper function to extract keywords from text (simple approach)
def extract_keywords(text: str) -> List[str]:
    # Convert to lowercase and split into words
    words = re.findall(r'\b\w+\b', text.lower())
    # Filter out common stop words
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'}
    keywords = [word for word in words if word not in stop_words and len(word) > 2]
    # Return unique keywords
    return list(set(keywords))

# Helper function to find relevant chunks using keyword matching
def find_relevant_chunks(query: str, top_k: int = 3) -> List[str]:
    if not documents:
        return []
    
    # Extract keywords from query
    query_keywords = set(extract_keywords(query))
    
    # Calculate keyword overlap scores
    scores = []
    for i, doc_keywords in enumerate(document_keywords):
        overlap = len(query_keywords.intersection(set(doc_keywords)))
        scores.append((i, overlap))
    
    # Sort by score and get top-k
    scores.sort(key=lambda x: x[1], reverse=True)
    top_indices = [i for i, score in scores[:top_k] if score > 0]
    
    # Return the relevant chunks
    relevant_chunks = [documents[i] for i in top_indices]
    return relevant_chunks

# Helper function to generate response
def generate_response(query: str, context: List[str]) -> str:
    # Handle common greetings
    query_lower = query.lower().strip()
    if query_lower in ["hi", "hello", "hey", "greetings"]:
        return "Hello! I'm your knowledge base assistant. How can I help you today?"
    elif query_lower in ["bye", "goodbye", "see you"]:
        return "Goodbye! Feel free to come back if you have more questions."
    elif query_lower in ["thanks", "thank you"]:
        return "You're welcome! Is there anything else I can help you with?"
    
    if not context:
        return "I don't have enough information to answer that question. Please add some documents to the knowledge base."
    
    # Combine context for response
    context_text = " ".join(context)
    
    # Simple response generation based on context
    return f"{context_text[:500]}"

# API Routes
@app.get("/")
async def root():
    return {"message": "Knowledge Base Chatbot API"}

@app.post("/add-document-url")
async def add_document_url(doc_url: DocumentURL):
    try:
        # Check if it's a Google Docs URL and handle accordingly
        if "docs.google.com/document" in doc_url.url:
            text = extract_text_from_google_docs(doc_url.url)
        else:
            text = extract_text_from_url(doc_url.url)
        
        # Split text into chunks
        chunks = split_text_into_chunks(text)
        
        # Add chunks to documents
        for chunk in chunks:
            documents.append(chunk)
            # Extract keywords for this chunk
            keywords = extract_keywords(chunk)
            document_keywords.append(keywords)
        
        return {"message": f"Document added successfully. Added {len(chunks)} chunks."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/add-document-file")
async def add_document_file(file: UploadFile = File(...)):
    try:
        # Read file content
        content = await file.read()
        text = content.decode('utf-8')
        
        # Split text into chunks
        chunks = split_text_into_chunks(text)
        
        # Add chunks to documents
        for chunk in chunks:
            documents.append(chunk)
            # Extract keywords for this chunk
            keywords = extract_keywords(chunk)
            document_keywords.append(keywords)
        
        return {"message": f"Document added successfully. Added {len(chunks)} chunks."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def get_documents():
    return {"documents": documents}

@app.post("/chat")
async def chat(chat_message: ChatMessage):
    try:
        # Add user message to conversation history
        conversation_history.append({"role": "user", "message": chat_message.message})
        
        # Find relevant chunks
        relevant_chunks = find_relevant_chunks(chat_message.message)
        
        # Generate response
        response = generate_response(chat_message.message, relevant_chunks)
        
        # Add bot response to conversation history
        conversation_history.append({"role": "bot", "message": response})
        
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
async def get_history():
    return {"history": conversation_history}

@app.delete("/history")
async def clear_history():
    conversation_history.clear()
    return {"message": "Conversation history cleared"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)