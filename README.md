# 🇮🇳 BIS SAATHI
### AI-Powered Intelligent Assistant for Indian Standards

**BIS SAATHI** is an AI-powered assistant designed to help users understand information related to the Bureau of Indian Standards (BIS).

The project uses Retrieval-Augmented Generation (RAG) and Large Language Models to retrieve relevant information from BIS documents and generate user-friendly answers.

> 🚧 **Project Status: Work in Progress**

## 🎯 Project Objective

To make BIS-related information easier to access and understand through an intelligent conversational assistant.

## ✨ Key Features

- Ask questions related to Indian Standards.
- Extract information from BIS PDF documents.
- Split documents into smaller text chunks.
- Generate text embeddings.
- Retrieve relevant information using vector similarity search.
- Generate AI-based answers using Groq LLM.
- Display document sources and page numbers.
- Interactive Streamlit interface.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| Groq LLM | AI answer generation |
| Transformers | Text embeddings |
| PyTorch | Embedding computation |
| NumPy | Vector similarity search |
| PyMuPDF | PDF text extraction |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
BIS_SAATHI/
│
├── backend/
│   ├── main.py
│   ├── rag/
│   │   ├── document_loader.py
│   │   ├── text_splitter.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── build_vector_db.py
│   │   └── ask_bis.py
│   │
│   └── services/
│       └── llm_service.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── pdfs/
│
├── vector_db/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Payal7860-singhaniya/BIS-SAATHI.git
```

### 2. Open the project directory

```bash
cd BIS-SAATHI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project root directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

## ▶️ Run the Application

From the project root directory, run:

```bash
python -m streamlit run frontend/app.py
```

The application will open in your browser.

## 🚀 Future Enhancements

- Complete backend API development.
- Improve document retrieval accuracy.
- Add support for more BIS documents.
- Improve error handling and validation.
- Deploy the application as a public website.
- Develop an Android application.

## 👩‍💻 Developer

**Payal Singhaniya**

AI & Machine Learning Student

## 📌 Project Status

BIS SAATHI is currently under active development. More features, improvements and testing will be added in future updates.