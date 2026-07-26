# 🩺 AI Health Symptom Information Assistant

An AI-powered health information assistant that uses **Retrieval-Augmented Generation (RAG)** to provide evidence-based health information from uploaded medical documents.

> **Note:** This application is intended for educational purposes only and does not replace professional medical advice.

---

# 📌 Features

- 🏠 Professional Streamlit Dashboard
- 🩺 AI Symptom Checker
- 💬 AI Medical Chat
- 📄 Upload Medical Documents (PDF, DOCX, TXT)
- 📚 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic Search using FAISS
- 🤖 Google Gemini Integration
- 📝 Chat History
- 📊 Document Statistics
- ⚠ Medical Disclaimer
- 📁 Logging and Error Handling

---

# 🛠 Technology Stack

### Frontend

- Streamlit
- HTML/CSS

### Backend

- Python

### AI & RAG

- Google Gemini
- Sentence Transformers
- FAISS
- LangChain

### Utilities

- pypdf
- python-docx
- python-dotenv

---

# 📂 Project Structure

AI_Health_Symptom_Assistant/

├── app.py

├── assets/

├── pages/

├── rag/

├── chatbot/

├── utils/

├── tests/

├── uploads/

├── logs/

├── data/

├── README.md

├── LICENSE

├── requirements.txt

└── .env

---

# 👥 Team Members

### Member 1 – Frontend

- Streamlit User Interface
- Dashboard
- Symptom Checker
- AI Medical Chat
- Upload Documents
- Chat History
- CSS Styling

---

### Member 2 – AI & RAG

- Document Loader
- Text Chunking
- Embeddings
- FAISS Vector Database
- Retriever
- Google Gemini
- RAG Pipeline

---

### Member 3 – Backend & Documentation

- Configuration
- Constants
- Helper Functions
- Logging
- Error Handling
- API Integration
- Testing
- Documentation

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/your-repository.git
```

Open the project folder:

```bash
cd AI_Health_Symptom_Assistant
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# ▶ Run Application

```bash
streamlit run app.py
```

---

# 🧪 Run Tests

Configuration

```bash
python -m tests.test_config
```

Helpers

```bash
python -m tests.test_helpers
```

Logger

```bash
python -m tests.test_logger
```

Error Handling

```bash
python -m tests.test_error_handling
```

API

```bash
python -m tests.test_api
```

Integration Testing

```bash
python -m tests.testing
```

---

# 📄 Supported Documents

- PDF
- DOCX
- TXT

---

# 📌 AI Workflow

1. Upload medical documents.
2. Documents are loaded.
3. Text is split into chunks.
4. Embeddings are generated.
5. FAISS index is created.
6. User enters a question.
7. Relevant chunks are retrieved.
8. Gemini generates the final response.
9. Answer is displayed with references.

---

# 📁 Logs

Application logs are stored in:

```
logs/application.log
```

---

# ⚠ Medical Disclaimer

This application provides educational information only.

It does not diagnose diseases or prescribe treatments.

Always consult a qualified healthcare professional for medical advice.

---

# 📜 License

This project is licensed under the MIT License.

See the LICENSE file for details.

---

# 📞 Contact

AI Health Symptom Information Assistant

Version 1.0

2026