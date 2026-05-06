from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

import re
import os

# -----------------------------
# 🚀 FastAPI app
# -----------------------------
app = FastAPI()

# ✅ CORS (for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

vector_store = None


# -----------------------------
# 🏠 Home
# -----------------------------
@app.get("/")
def home():
    return {"message": "RAG API (Final Production Version) 🚀"}


# -----------------------------
# 📌 Upload PDF
# -----------------------------
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_store

    try:
        # ✅ Validate PDF
        if not file.filename.endswith(".pdf"):
            return {"error": "Only PDF files are allowed"}

        file_path = "temp.pdf"

        # ✅ Read file safely
        contents = await file.read()

        if not contents:
            return {"error": "Uploaded file is empty"}

        # ✅ Save PDF
        with open(file_path, "wb") as f:
            f.write(contents)

        print("📄 PDF saved successfully")

        # ✅ Load PDF
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        if not documents:
            return {"error": "Could not read PDF"}

        print(f"📚 Loaded {len(documents)} pages")

        # ✅ Split text
        splitter = CharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        texts = splitter.split_documents(documents)

        print(f"✂️ Created {len(texts)} chunks")

        # ✅ Embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        # ✅ Vector DB
        vector_store = FAISS.from_documents(
            texts,
            embeddings
        )

        return {
            "message": "PDF uploaded successfully"
        }

    except Exception as e:
        print("UPLOAD ERROR:", str(e))

        return {
            "error": str(e)
        }


# -----------------------------
# 📌 Ask Question
# -----------------------------
@app.get("/ask")
async def ask_question(query: str):
    global vector_store

    try:
        if vector_store is None:
            return {"error": "Upload a PDF first"}

        docs = vector_store.similarity_search(query, k=3)
        context = "\n\n".join([doc.page_content for doc in docs])

        if not context:
            return {"answer": "No relevant content found."}

        # 🎯 Skill extraction logic
        if "skill" in query.lower():

            match = re.search(
                r"Technical Skills(.*?)(Professional Experience|Projects|Education)",
                context,
                re.DOTALL | re.IGNORECASE
            )

            if not match:
                return {"answer": "Could not find skills section."}

            skills_text = match.group(1)
            skills_text = skills_text.replace("\n", " ")

            sections = re.split(
                r"(Full Stack & MERN:|AI & Machine Learning:|Data Engineering & MLOps:|Cloud & Deployment:|Security & Compliance:|Tools:)",
                skills_text
            )

            formatted_output = []

            for i in range(1, len(sections), 2):
                title = sections[i].strip()
                values = sections[i + 1]

                items = re.split(r",|\n", values)

                clean_items = []
                for item in items:
                    item = item.strip()

                    # 🔥 Fix broken patterns
                    item = item.replace("(Airflow", "Airflow")
                    item = item.replace("dbt)", "dbt")

                    # Split merged words
                    if "ETL tools Airflow" in item:
                        clean_items.extend(["ETL tools", "Airflow"])
                        continue

                    if 2 < len(item) < 50:
                        clean_items.append(item)

                # Remove duplicates
                unique_items = list(dict.fromkeys(clean_items))

                if unique_items:
                    formatted_output.append(
                        f"{title}\n- " + "\n- ".join(unique_items)
                    )

            if formatted_output:
                return {"answer": "\n\n".join(formatted_output)}

        # 👉 fallback
        return {"answer": context[:500]}

    except Exception as e:
        print("ASK ERROR:", e)
        return {"error": str(e)}