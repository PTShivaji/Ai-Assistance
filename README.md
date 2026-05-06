# 🤖 AI Resume Assistant (RAG-Based)

A premium full-stack AI Resume Assistant built using:

*  React.js (Frontend)
*  FastAPI (Backend)
*  LangChain + FAISS (RAG)
*  HuggingFace Embeddings
*  PDF Resume Parsing
*  AI-powered Question Answering

---

#  Features

## Upload Resume PDF

* Upload any resume PDF
* Extracts text automatically

##  AI Chat

Ask questions like:

* What skills are mentioned?
* What projects are included?
* Summarize the resume
* What technologies are used?

##  RAG Pipeline

* PDF ingestion
* Text chunking
* Vector embeddings
* Semantic search
* Context-based responses

## Premium UI

* Glassmorphism UI
* ChatGPT-style layout
* Responsive design
* Modern animations

---

#  Tech Stack

## Frontend

* React.js
* CSS3
* Fetch API

## Backend

* FastAPI
* LangChain
* FAISS
* HuggingFace Embeddings
* PyPDFLoader

---

#  Project Structure

```bash
rag-chatbot/
│
├── backend/
│   ├── main.py
│   ├── venv/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── App.css
│   └── package.json
│
└── README.md
```

---

#  Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/PTShivaji/Ai-Assistance.git
cd Ai-Assistance
```

---

#  Backend Setup

## 2️⃣ Create Virtual Environment

```bash
cd backend
python -m venv venv
```

## 3️⃣ Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install fastapi uvicorn langchain langchain-community langchain-huggingface sentence-transformers faiss-cpu pypdf python-multipart
```

---

## 5️⃣ Run Backend

```bash
python -m uvicorn main:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

---

#  Frontend Setup

## 6️⃣ Open Frontend

```bash
cd frontend
```

## 7️⃣ Install Dependencies

```bash
npm install
```

## 8️⃣ Run Frontend

```bash
npm run dev
```

Frontend runs on:

```bash
http://localhost:5173
```

---

#  Screenshots

## Premium AI Resume Assistant UI

* PDF Upload
* AI Chat Interface
* Skills Extraction
* Resume Question Answering

---

#  Example Questions

```bash
What skills are mentioned?
```

```bash
Summarize this resume
```

```bash
What projects are included?
```

```bash
What technologies does the candidate know?
```

---

#  Future Improvements

* ATS Resume Score
* Job Match Percentage
* Resume Improvement Suggestions
* Authentication System
* Cloud Deployment
* Multi-PDF Support

---

# Deployment

Frontend:

* Vercel
* Netlify

Backend:

* Render
* Railway
* AWS

---

#  Author

## Shivaji T

* MERN Stack Developer
* AI/ML Enthusiast
* Full Stack Engineer

GitHub:

```bash
https://github.com/PTShivaji
```

---

# If you like this project

Give it a star on GitHub ⭐
