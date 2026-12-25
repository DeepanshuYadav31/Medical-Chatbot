
# 🩺 Medical Chatbot – AI-Powered Medical Information Assistant

An AI-powered medical chatbot built using **Retrieval-Augmented Generation (RAG)** that answers medical and healthcare-related questions using information retrieved from a medical PDF knowledge base.

The project uses **LangChain, Groq LLM, ChromaDB, and Hugging Face embeddings** to generate context-aware responses through two web interfaces:

- **Streamlit:** Publicly deployed chatbot.
- **Flask:** Original application for local execution.

## 🌐 Live Demo

Try the deployed chatbot here:

**[Open Medical Chatbot](https://medical-chatbot-afkezrbxgkg6f7gdwfqgab.streamlit.app/)**

**Note:** This project is hosted on Streamlit Community Cloud.
Due to inactivity, the application may temporarily go to sleep.
If you see a sleeping-page message, click
"Yes, get this app back up!" and wait for the application to restart.


## 📸 Screenshots

### Chatbot Homepage
![Medical Chatbot Homepage](screenshots/homepage.png)

### Medical Question and Answer
![Medical Chatbot Response](screenshots/medical-response.png)

### Follow-up Conversation
![Medical Chatbot Follow-up](screenshots/follow-up.png)

## 🚀 Features

- **AI-Powered Conversations:** Ask medical and healthcare-related questions in natural language.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from the medical knowledge base before generating responses.
- **PDF Document Processing:** Extracts and processes text from medical PDF documents.
- **Semantic Search:** Uses Hugging Face sentence embeddings to find relevant document sections.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Context-Aware Responses:** Maintains conversation history to understand follow-up questions during a session.
- **Streamlit Interface:** Provides an interactive, publicly accessible chatbot.
- **Flask Interface:** Retains the original locally runnable web application.
- **Medical Information Safeguards:** Instructs the chatbot to avoid unsupported medical claims and communicate when information is unavailable.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline and LLM orchestration |
| Groq API | Large Language Model inference |
| OpenAI GPT-OSS 120B (via Groq) | Response generation |
| Hugging Face | Text embedding model |
| Sentence Transformers | Semantic text embeddings |
| ChromaDB | Vector database |
| Flask | Original backend web framework |
| Streamlit | Interactive chatbot interface |
| HTML, CSS, JavaScript | Flask frontend development |
| PyPDF | PDF text extraction |

## 🧠 How It Works

The chatbot follows a Retrieval-Augmented Generation (RAG) architecture.

### 1. Document Processing

- Loads the medical PDF using `PyPDFLoader`.
- Extracts text from the document.
- Splits the extracted text into smaller chunks using `RecursiveCharacterTextSplitter`.
- Uses a chunk size of 500 characters with an overlap of 20 characters.

### 2. Text Embedding

- Converts text chunks into numerical vector representations.
- Uses the `sentence-transformers/all-MiniLM-L6-v2` embedding model.

### 3. Vector Storage

- Stores the generated embeddings in ChromaDB.
- Enables semantic similarity searches to retrieve relevant document sections.

### 4. Question Retrieval

- Accepts a user's question through the chatbot interface.
- Retrieves relevant document chunks from ChromaDB.
- Uses conversation history to understand follow-up questions.

### 5. Response Generation

- Sends the user's question and retrieved context to the Groq-hosted LLM.
- Generates a response based on the available medical information and instructions.
- Displays the response in the chatbot interface.

## 🏗️ Project Structure

```text
Medical-Chatbot/
│
├── data/
│   └── Medical_book.pdf
│
├── src/
│   ├── __init__.py
│   ├── helper.py
│   └── prompt.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── chat.html
│
├── app.py
├── streamlit_app.py
├── store_index.py
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
```

**Note:** `chroma_db/`, the virtual environment, and `.env` are generated or maintained locally and are excluded from GitHub through `.gitignore`. The deployed Streamlit application initializes its vector database from the PDF when necessary.

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.12
- Git
- Groq API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/DeepanshuYadav31/Medical-Chatbot.git
```

Navigate to the project directory:

```bash
cd Medical-Chatbot
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv medibot
```

Activate the virtual environment.

**macOS / Linux:**

```bash
source medibot/bin/activate
```

**Windows:**

```bash
medibot\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the root directory and add:

```env
GROQ_API_KEY=your_groq_api_key
FLASK_SECRET_KEY=your_secret_key
```

Replace the placeholder values with your actual credentials.

- Get your Groq API key from [Groq Console](https://console.groq.com/).
- Use a secure, randomly generated value for `FLASK_SECRET_KEY`.

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

### Step 5: Build the Vector Database

For the original Flask application, run:

```bash
python store_index.py
```

This processes the medical PDF, generates embeddings, and stores them in the local ChromaDB vector database.

### Step 6: Run the Application

**Option A: Run the Flask Application**

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:8080
```

**Option B: Run the Streamlit Application**

```bash
streamlit run streamlit_app.py
```

Streamlit will provide a local URL in the terminal, usually:

```text
http://localhost:8501
```

The Streamlit application can initialize its vector database from the medical PDF when the database is empty.

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access the Groq LLM service |
| `FLASK_SECRET_KEY` | Secret key used for Flask session management |

To generate a secure Flask secret key, run:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value and use it as your `FLASK_SECRET_KEY` in the `.env` file.

## ☁️ Deployment – Streamlit Community Cloud

The Streamlit version of this project is deployed using Streamlit Community Cloud.

**Deployment configuration:**

- GitHub Repository: `DeepanshuYadav31/Medical-Chatbot`
- Branch: `main`
- Main file: `streamlit_app.py`
- Python Version: 3.12

### Configure Streamlit Secrets

Add your Groq API key in the application's Streamlit Cloud settings under **Secrets**:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Do not commit API keys or other secrets to GitHub.

### Vector Database Initialization

The local ChromaDB directory is not committed to GitHub.

When the deployed application starts and finds an empty vector database, it processes the medical PDF and creates the required embeddings. Documents are inserted in batches to avoid ChromaDB batch-size limitations.

**Live Application:**  
https://medical-chatbot-afkezrbxgkg6f7gdwfqgab.streamlit.app/

## 🤖 Models Used

**LLM:** `openai/gpt-oss-120b` through the Groq API.

**Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face.

The embedding model is used for generating document embeddings, while the Groq API is used for language model inference.

## ⚠️ Medical Disclaimer

This chatbot is developed for educational and informational purposes only.

- It is not a substitute for professional medical advice, diagnosis, or treatment.
- Responses are generated using AI and may contain inaccuracies.
- The chatbot relies on information retrieved from its available medical knowledge base, which may not contain the latest medical research or treatment guidelines.
- Always consult a qualified healthcare professional for medical concerns.
- Do not use this application for medical emergencies.

The medical PDF used as the knowledge source is an older reference. Its information should not be treated as current clinical guidance.

## 🔮 Future Improvements

- Expand the medical knowledge base with additional reliable and up-to-date documents.
- Add source references and document citations for retrieved information.
- Implement persistent conversation history.
- Improve deployment reliability and application performance.
- Enhance retrieval accuracy and response quality.

## 👨‍💻 Author

**Deepanshu Yadav**

GitHub: [DeepanshuYadav31](https://github.com/DeepanshuYadav31)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.
