# 🩺 Medical Chatbot – AI-Powered Medical Information Assistant

An AI-powered medical chatbot built using **Retrieval-Augmented Generation (RAG)** that answers medical and healthcare-related questions using information retrieved from a medical PDF knowledge base.

The application uses **LangChain, Groq LLM, ChromaDB, and Hugging Face embeddings** to provide context-aware responses through an interactive web interface built with Flask, HTML, CSS, and JavaScript.

## 🚀 Features

- **AI-Powered Conversations:** Ask medical and healthcare-related questions in natural language.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from the medical knowledge base before generating responses.
- **PDF Document Processing:** Extracts and processes text from medical PDF documents.
- **Semantic Search:** Uses Hugging Face sentence embeddings to find relevant document sections.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Context-Aware Responses:** Maintains conversation history to understand follow-up questions.
- **Interactive Web Interface:** Simple and user-friendly chatbot interface.
- **Chat Management:** Clear the current conversation and start a new one.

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
| Flask | Backend web framework |
| HTML, CSS, JavaScript | Frontend development |
| PyPDF | PDF text extraction |

## 🧠 How It Works

The chatbot follows a Retrieval-Augmented Generation (RAG) architecture.

### 1. Document Processing
- Loads medical PDF documents using PyPDFLoader.
- Extracts text from the documents.
- Splits the extracted text into smaller chunks using RecursiveCharacterTextSplitter.

### 2. Text Embedding
- Converts text chunks into numerical vector representations.
- Uses the `sentence-transformers/all-MiniLM-L6-v2` embedding model.

### 3. Vector Storage
- Stores the generated embeddings in ChromaDB.
- Enables efficient semantic similarity searches.

### 4. Question Retrieval
- Accepts a user's question through the chatbot interface.
- Retrieves the most relevant document chunks from ChromaDB.
- Uses conversation history to understand follow-up questions.

### 5. Response Generation
- Sends the user's question and retrieved context to the Groq-hosted LLM.
- Generates a context-aware response based on the available medical information.
- Displays the response in the chatbot interface.

## 🏗️ Project Structure

```text
Medical-Chatbot/
│
├── data/
│   └── Medical_book.pdf
│
├── chroma_db/
│   └── ChromaDB vector database files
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
├── store_index.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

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

Create a `.env` file in the root directory and add the following:

```env
GROQ_API_KEY=your_groq_api_key
FLASK_SECRET_KEY=your_secret_key
```

Replace the placeholder values with your actual credentials.

- Get your Groq API key from [Groq Console](https://console.groq.com/).
- Use a secure, randomly generated value for `FLASK_SECRET_KEY`.

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

### Step 5: Build the Vector Database

Run the following command to process the medical PDF documents and create the ChromaDB vector database:

```bash
python store_index.py
```

This step processes the documents, generates embeddings, and stores them in ChromaDB.

### Step 6: Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:8080
```

You can now interact with the Medical Chatbot.

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access the Groq LLM service |
| `FLASK_SECRET_KEY` | Secret key used for Flask session management |

To generate a secure Flask secret key, run the following command in your terminal:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value and use it as your `FLASK_SECRET_KEY` in the `.env` file.

## 🤖 Models Used

**LLM:** `openai/gpt-oss-120b` through Groq API.

**Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face.

The embedding model runs locally, while the Groq API is used for language model inference.

## ⚠️ Medical Disclaimer

This chatbot is developed for educational and informational purposes only.

- It is not a substitute for professional medical advice, diagnosis, or treatment.
- The responses are generated using AI and may contain inaccuracies.
- Always consult a qualified healthcare professional for medical concerns.
- Do not use this application for medical emergencies.

## 🔮 Future Improvements

- Improve deployment reliability and application performance.
- Implement persistent conversation history.
- Expand the medical knowledge base with additional reliable documents.
- Add source references for retrieved information.

## 👨‍💻 Author

**Deepanshu Yadav**

GitHub: [DeepanshuYadav31](https://github.com/DeepanshuYadav31)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.