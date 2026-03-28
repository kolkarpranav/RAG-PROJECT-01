# 🧠 DocuMind AI – Enterprise Document Intelligence Assistant

## 🚀 Overview

DocuMind AI is a Retrieval-Augmented Generation (RAG) system that enables users to query enterprise documents such as PDFs, SOPs, manuals, and policies.

## ✨ Features

* 📄 Multi-document support (PDFs)
* 🔍 Semantic search using embeddings
* 🧠 AI-powered answers using Groq (LLaMA)
* 📄 Source citation (file + page)
* 📊 Confidence scoring
* 🌐 Streamlit UI

## 🏗️ Tech Stack

* LangChain
* Groq API
* ChromaDB
* HuggingFace Embeddings
* Streamlit

## ▶️ How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Add API key

Create `.env` file:
GROQ_API_KEY=your_key

### 3. Ingest data

python src/ingestion.py

### 4. Run app

streamlit run app.py

## 💼 Use Cases

* HR policy assistant
* Product manual chatbot
* SOP retrieval system
* Customer support assistant

## 🚀 Future Improvements

* Chat memory
* Multi-query retrieval
* Authentication system
* Deployment with FastAPI + React
