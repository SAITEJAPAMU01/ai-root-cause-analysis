# ------------------ LOG DATA ------------------
logs = [
    "Error: Connection refused on port 5432. Database not running.",
    "Error: Out of memory. System RAM exceeded.",
    "Error: Disk space full. Cannot write data.",
    "Error: Kubernetes pod crash due to image pull error.",
    "Error: Timeout while connecting to server."
]

print("Logs loaded successfully!")

# ------------------ EMBEDDINGS ------------------
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(logs)

print("Embeddings created!")

# ------------------ FAISS ------------------
import faiss
import numpy as np

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

print("FAISS index ready!")

# ------------------ SEARCH FUNCTION ------------------
def search(query):
    query_embedding = model.encode([query])
    D, I = index.search(np.array(query_embedding), k=2)
    results = [logs[i] for i in I[0]]
    return results

# ------------------ LLM ------------------
from transformers import pipeline

llm = pipeline("text-generation", model="gpt2")

# ------------------ MAIN FUNCTION ------------------
def get_answer(query):
    similar_logs = search(query)
    context = " ".join(similar_logs)

    prompt = f"""
    You are an expert DevOps engineer.

    Context:
    {context}

    User Query:
    {query}

    Give:
    Root Cause:
    Solution:
    """

    response = llm(prompt, max_length=200, num_return_sequences=1)[0]['generated_text']

    # Clean output
    answer = response.replace(prompt, "").strip()

    return answer