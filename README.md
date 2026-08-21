# README.md

```markdown
# 📚 RAG Document Question Answering System

A complete Retrieval-Augmented Generation (RAG) system with a Flask backend and Android Kotlin frontend that allows users to upload PDF documents and ask intelligent questions about them using AI-powered retrieval and generation.

## 🎯 Overview

This project implements a sophisticated Document Question Answering System that combines the power of RAG (Retrieval-Augmented Generation) with a mobile-first approach. Users can upload PDF documents and ask questions in natural language, receiving accurate answers based on the document content.

### Key Features

- 📄 **PDF Upload & Processing**: Seamlessly upload and process PDF documents
- 🔍 **Intelligent Retrieval**: Uses semantic search to find relevant information
- 🤖 **AI-Powered Answers**: Generates accurate responses using OpenAI GPT
- 📱 **Modern Android UI**: Clean, intuitive mobile interface
- ⚡ **Real-time Processing**: Quick document processing and response generation
- 🔒 **Privacy-Focused**: Documents processed locally on your server

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Android App (Kotlin)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │  Upload PDF  │  │   Ask Q&A    │  │  View Chat   │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
│                          │                                  │
│                    Retrofit API                            │
└──────────────────────────┬──────────────────────────────────┘
│ HTTP/JSON
▼
┌─────────────────────────────────────────────────────────────┐
│                    Flask Backend (Python)                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │   Document   │  │  RAG Engine  │  │   OpenAI     │   │
│  │  Processor   │──│  (ChromaDB)  │──│    GPT       │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
│                          │                                  │
│                  Sentence Transformers                      │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
RAG-Document-Assistant/
│
├── backend/                           # Flask API Server
│   ├── app.py                        # Main application entry point
│   ├── rag_engine.py                 # RAG implementation with ChromaDB
│   ├── document_processor.py         # PDF text extraction & chunking
│   ├── requirements.txt              # Python dependencies
│   ├── models/                       # Data models
│   │   └── __init__.py
│   ├── utils/                        # Utility functions
│   │   ├── __init__.py
│   │   └── embeddings.py            # Embedding generation
│   ├── uploads/                      # Uploaded PDF storage
│   └── chroma_db/                    # Vector database storage
│
├── android-app/                       # Android Application
│   ├── app/
│   │   ├── src/
│   │   │   ├── main/
│   │   │   │   ├── java/
│   │   │   │   │   └── a3_1_mod3_cs1/
│   │   │   │   │       └── mounika/
│   │   │   │   │           ├── MainActivity.kt
│   │   │   │   │           ├── DocumentUploadActivity.kt
│   │   │   │   │           ├── ChatActivity.kt
│   │   │   │   │           ├── api/
│   │   │   │   │           │   ├── ApiService.kt
│   │   │   │   │           │   ├── RetrofitClient.kt
│   │   │   │   │           │   └── models/
│   │   │   │   │           │       ├── Question.kt
│   │   │   │   │           │       ├── Answer.kt
│   │   │   │   │           │       └── Document.kt
│   │   │   │   │           └── adapters/
│   │   │   │   │               └── MessageAdapter.kt
│   │   │   │   ├── res/
│   │   │   │   │   ├── layout/
│   │   │   │   │   │   ├── activity_main.xml
│   │   │   │   │   │   ├── activity_upload.xml
│   │   │   │   │   │   ├── activity_chat.xml
│   │   │   │   │   │   └── item_message.xml
│   │   │   │   │   ├── values/
│   │   │   │   │   │   ├── colors.xml
│   │   │   │   │   │   ├── strings.xml
│   │   │   │   │   │   └── themes.xml
│   │   │   │   │   └── drawable/
│   │   │   │   │       ├── ic_upload.xml
│   │   │   │   │       ├── ic_chat.xml
│   │   │   │   │       ├── bg_user_message.xml
│   │   │   │   │       └── bg_assistant_message.xml
│   │   │   │   └── AndroidManifest.xml
│   │   │   └── test/
│   │   └── build.gradle.kts
│   ├── build.gradle.kts
│   └── settings.gradle.kts
│
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

#### Backend Requirements
- Python 3.8 or higher
- pip (Python package manager)
- OpenAI API key (optional, for GPT responses)

#### Android Requirements
- Android Studio Arctic Fox or higher
- Android SDK 24+
- JDK 11+

### Installation

#### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/RAG-Document-Assistant.git
cd RAG-Document-Assistant
```

#### 2. Backend Setup

Navigate to the backend directory and set up the Python environment:

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up OpenAI API key (optional)
export OPENAI_API_KEY="your-openai-api-key"
# On Windows:
set OPENAI_API_KEY="your-openai-api-key"
```

#### 3. Android Setup

1. Open Android Studio
2. Select "Open an existing project"
3. Navigate to the `android-app` directory
4. Wait for Gradle sync to complete
5. Update the base URL in `RetrofitClient.kt`:
    - **For Emulator**: `http://10.0.2.2:5000/`
    - **For Physical Device**: `http://YOUR_IP_ADDRESS:5000/`

### Running the Application

#### 1. Start the Backend Server

```bash
cd backend
python app.py
```

The server will start at `http://localhost:5000`

#### 2. Run the Android App

1. Connect your Android device or start an emulator
2. Click the "Run" button in Android Studio
3. The app will install and launch automatically

## 📱 App Screens

### 1. Main Screen
- Two main actions: Upload Document and Start Chat
- Clean, intuitive interface

### 2. Document Upload
- Select PDF files from device storage
- Upload and process documents
- Real-time status updates

### 3. Chat Interface
- Ask questions about uploaded documents
- View conversation history
- AI-generated responses with context

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check endpoint |
| `/upload` | POST | Upload and process PDF documents |
| `/ask` | POST | Ask questions about uploaded documents |
| `/clear` | POST | Clear all uploaded documents |

### API Usage Examples

#### Upload Document
```bash
curl -X POST -F "file=@document.pdf" http://localhost:5000/upload
```

#### Ask Question
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic?"}' \
  http://localhost:5000/ask
```

## 🛠️ Technology Stack

### Backend
- **Flask**: Lightweight web framework
- **ChromaDB**: Vector database for embeddings
- **Sentence Transformers**: Embedding generation
- **OpenAI GPT**: Language model for answer generation
- **PyPDF2**: PDF text extraction

### Android
- **Kotlin**: Modern programming language
- **Retrofit**: HTTP client for API calls
- **RecyclerView**: Efficient list rendering
- **Coroutines**: Async operations
- **Material Design**: UI components

## 🔄 Workflow

1. **Document Upload**
    - User selects PDF file
    - Backend extracts text content
    - Text is split into chunks
    - Chunks are embedded and stored in vector database

2. **Question Answering**
    - User asks a question
    - Question is embedded
    - Similar chunks retrieved from database
    - Context is passed to LLM
    - Generated answer is returned

## 📊 Performance Optimization

- **Chunking Strategy**: Optimal chunk size of 1000 tokens with 100 token overlap
- **Embedding Cache**: Pre-computed embeddings for faster retrieval
- **Database Indexing**: HNSW algorithm for efficient similarity search
- **Async Processing**: Non-blocking API calls in Android

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -m pytest tests/
```

### Android Testing
Run tests in Android Studio:
1. Navigate to `app/src/test`
2. Right-click and select "Run Tests"

## 🐛 Troubleshooting

### Common Issues

#### Backend Server Won't Start
- Check if port 5000 is in use
- Ensure all dependencies are installed
- Verify Python version compatibility

#### Android App Can't Connect
- Check if backend server is running
- Verify IP address in RetrofitClient
- Ensure device and computer are on same network

#### Upload Fails
- Check file size limits
- Ensure file is valid PDF
- Verify write permissions in uploads directory

## 🔐 Security Considerations

- **Input Validation**: All file uploads are validated
- **Error Handling**: Comprehensive error management
- **No Data Persistence**: Documents are not permanently stored
- **Local Processing**: All processing happens on local server

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT API
- ChromaDB team for vector database
- Android Open Source Project
- All contributors and users

## 📞 Support

For support, email support@example.com or open an issue in the GitHub repository.

## 🚀 Future Enhancements

- [ ] Support for multiple document formats (DOCX, TXT)
- [ ] User authentication and document management
- [ ] Advanced analytics and insights
- [ ] Multi-language support
- [ ] Offline mode for basic features
- [ ] Push notifications for document processing
- [ ] Batch document upload
- [ ] Export answers and conversations
- [ ] Voice input for questions

---

## 🎯 Quick Start Commands

```bash
# Clone repository
git clone https://github.com/yourusername/RAG-Document-Assistant.git

# Backend
cd RAG-Document-Assistant/backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"  # optional
python app.py

# Android App
# Open android-app in Android Studio
# Update RetrofitClient.kt with server IP
# Build and run
```



## 🏷️ Tags

`#RAG` `#AI` `#Android` `#Kotlin` `#Flask` `#Python` `#OpenAI` `#DocumentQA` `#MachineLearning` `#MobileApp` `#VectorDatabase` `#Embeddings`

---

Made with ❤️ by Mounika
```