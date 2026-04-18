# Document Intelligence Platform 📚🤖

A full-stack AI-powered application that automates book data collection and enables intelligent querying using a **RAG (Retrieval-Augmented Generation)** pipeline with local LLM integration.

## 🌟 Key Features
- **Automated Scraping:** Uses Selenium to collect book metadata (titles, ratings, descriptions) from the web.
- **RAG Pipeline:** Implements semantic search using `ChromaDB` and `Sentence-Transformers` for accurate context retrieval.
- **Local LLM Integration:** Connected to **LM Studio** (Mistral/Llama) for private, offline AI insights and Q&A.
- **Modern UI:** Responsive dashboard built with **Next.js 14**, **Tailwind CSS**, and **Lucide Icons**.

## 🛠️ Tech Stack
- **Frontend:** Next.js (App Router), Tailwind CSS, Axios
- **Backend:** Django REST Framework
- **Vector Database:** ChromaDB
- **Automation:** Selenium
- **AI Models:** Sentence-Transformers (Embeddings) + Mistral-7B (Inference via LM Studio)

## 📸 Screenshots
*(Tip: Add your images here after uploading them to a folder named 'screenshots')*
1. **Dashboard View**
2. **AI Q&A Interface**
3. **Automated Scraper in Terminal**

## 🚀 Setup & Installation

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver