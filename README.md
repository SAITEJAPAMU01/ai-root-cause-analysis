# 🚀 AI Root Cause Analysis Assistant (RAG + LLM)

## 📌 Overview

This project is an AI-powered Root Cause Analysis Assistant that helps identify system issues and suggest solutions automatically. It uses a combination of Retrieval-Augmented Generation (RAG) and a Large Language Model (LLM) to analyze error logs and provide intelligent insights.

---

## 🎯 Problem Statement

In real-world systems (DevOps, Cloud, Data Centers), engineers frequently encounter errors such as:

* Database connection failures
* Server timeouts
* Kubernetes pod crashes
* Memory and disk issues

Manually analyzing logs is time-consuming and inefficient.

👉 This project automates the process of understanding errors and suggesting fixes.

---

## 💡 Solution

The system takes an error query as input and:

1. Retrieves similar logs using semantic search
2. Uses an LLM to analyze the issue
3. Generates:

   * Root Cause
   * Solution

---

## 🧠 Architecture

User Input → Embedding Model → FAISS Search → Context Retrieval → LLM → Output

---

## ⚙️ Tech Stack

* Python
* Sentence Transformers (for embeddings)
* FAISS (for similarity search)
* Transformers (LLM - GPT2 / DistilGPT2)
* Streamlit (UI)

---

## 🔍 How It Works

### 1. Log Storage

A set of predefined system logs is stored.

### 2. Embedding Generation

Logs are converted into vector embeddings using a Sentence Transformer model.

### 3. Similarity Search (RAG)

When a user enters an error:

* The query is converted into an embedding
* FAISS retrieves the most similar logs

### 4. LLM Processing

The retrieved logs are passed as context to the LLM, which generates:

* Root cause
* Solution

### 5. User Interface

A simple Streamlit web app allows users to:

* Enter error messages
* View AI-generated analysis

---

## 🧪 Example Input

database connection error

---

## ✅ Example Output

Root Cause:

* Database service not running
* Port 5432 blocked

Solution:

* Restart database service
* Check port configuration
* Verify network connectivity

---

## 🚀 How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/your-username/ai-root-cause-analysis.git
```

2. Navigate to project folder:

```bash
cd ai-root-cause-analysis
```

3. Install dependencies:

```bash
pip install sentence-transformers transformers faiss-cpu streamlit
```

4. Run the application:

```bash
streamlit run app.py
```

---

## 🔥 Key Features

* AI-based log analysis
* Retrieval-Augmented Generation (RAG)
* Semantic search using FAISS
* Real-time error explanation
* User-friendly web interface

---

## 📈 Future Improvements

* Use advanced LLMs (Llama, Mistral)
* Add real-time log ingestion
* Deploy as a web service
* Improve accuracy with fine-tuning

---

## 👨‍💻 Author

Sai Teja

---

## ⭐ Conclusion

This project demonstrates how AI can be used to automate debugging and root cause analysis, reducing manual effort and improving efficiency in real-world systems.
