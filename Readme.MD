# 🤖 Health RAG Chatbot

## ⚠️ IMPORTANT NOTES - READ BEFORE RUNNING

Everything is already configured and set up. The following API keys are already working:
- **QDRANT_URL** = Vector Database URL (stores all document embeddings - do not change)
- **GEMINI_API_KEY** = Used for creating embeddings (do not change)
- **GROQ_API_KEY** = Used for generating answers (may need to refresh - see below)

**You do NOT need to change anything — just run the commands below.**

---

## 🚀 HOW TO RUN

### Step 1. Install dependencies
pip install -r requirements.txt

### Step 2 — Start Backend
Open terminal in project folder and run:
```bash
uvicorn main:app --reload
```
Backend will start at: `http://127.0.0.1:8000`

### Step 3 — Start Frontend
Open a NEW terminal and run:
```bash
cd frontend/UI
streamlit run app.py --server.port 5403
```
Frontend will open at: `http://127.0.0.1:5403`

### Step 4 — Open Browser
Go to `http://127.0.0.1:5403` and start chatting! ✅

---

## ⚠️ IF YOU GET TOKEN LIMIT ERROR

If chatbot stops responding and shows error — this means Groq daily token limit is reached.

**Fix (2 minutes):**
1. Go to **https://console.groq.com**
2. Sign up for free account
3. Go to **API Keys** section
4. Click **Create API Key**
5. Copy the new key
6. Open `.env` file in project folder
7. Replace `GROQ_API_KEY` value with new key
8. Restart backend: `uvicorn main:app --reload`
9. Everything will work normally again ✅

---






## 📁 Project Structure

```
DEMO BOT/
├── main.py              ← FastAPI backend
├── services.py          ← Embedding + chunking logic
├── .env                 ← Your API keys 
├── requirements.txt     ← Python dependencies
├── README.md            ← This file
└── frontend/
    └── UI/
        └── app.py       ← Streamlit chat interface
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/load-and-chunk` | POST | Upload TXT file and get chunks |
| `/embed-and-store` | POST | Embed chunks and store in Qdrant |
| `/ask` | GET | Ask a question and get answer |

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Backend | FastAPI |
| Embeddings | Google Gemini (gemini-embedding-001) |
| Vector Database | Qdrant Cloud |
| LLM | Groq (llama-3.3-70b-versatile) |
| Frontend | Streamlit |

---

## 📞 Support

If you face any issues during setup please contact .