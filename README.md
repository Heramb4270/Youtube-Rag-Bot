# YouTube RAG Chatbot 🤖📺

 AI-powered chatbot that allows users to ask questions about any YouTube video using Retrieval-Augmented Generation (RAG) technology powered by Google's Gemini AI.

## ✨ Features

- **🔑 API Key Verification**: Secure validation of Gemini API keys before processing
- **📹 YouTube Video Processing**: Extract and process transcripts from any YouTube video
- **💬 Intelligent Chat Interface**: Ask questions about video content with AI-powered responses
- **🎨 Modern UI**: Beautiful, responsive Next.js frontend 
- **⚡ Real-time Processing**: Live video processing with loading states and progress indicators
- **🔄 Session Management**: Easy reset and new session functionality

## 🛠️ Technology Stack

### Frontend
- **Next.js 14** - React framework for the web interface
- **Tailwind CSS** - Utility-first CSS framework for styling
- **React Hooks** - State management and side effects

### Backend
- **Flask** - Python web framework for API endpoints
- **LangChain** - Framework for building LLM applications
- **Google Gemini AI** - Large language model for generating responses
- **FAISS** - Vector database for similarity search
- **HuggingFace Transformers** - Sentence embeddings
- **YouTube Transcript API** - Extract video transcripts

### Key Libraries
- `langchain-google-genai` - Gemini AI integration
- `langchain-community` - Community tools for LangChain
- `sentence-transformers` - Text embeddings
- `faiss-cpu` - Vector similarity search
- `youtube-transcript-api` - YouTube transcript extraction
- `flask-cors` - Cross-origin resource sharing

## 📁 Project Structure

```
Youtube RAG Chatbot/
├── frontend/
│   └── app/
│       └── page.js           # Main Next.js application
├── backend/
│   ├── server.py             # Flask API server
│   ├── requirements.txt      # Python dependencies
│   └── rag_setup/
│       ├── __init__.py
│       └── youtube_api_rag.py # RAG implementation
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- **Node.js** (v14 or higher)
- **Python** (3.8 or higher)
- **Google Gemini API Key** - Get yours from [Google AI Studio](https://makersuite.google.com/app/apikey)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Youtube RAG Chatbot"
   ```

2. **Set up Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Set temporary directory to avoid disk space issues
   export TMPDIR=/home/$(whoami)/tmp
   mkdir -p ~/tmp
   
   pip install --no-cache-dir -r requirements.txt
   ```

3. **Set up Frontend**
   ```bash
   cd ../frontend
   npm install
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   cd backend
   source venv/bin/activate
   python server.py
   ```
   The backend will run on `http://localhost:5000`

2. **Start the Frontend Application**
   ```bash
   cd frontend
   npm run dev
   ```
   The frontend will run on `http://localhost:3000`

## 🎯 How to Use

1. **Enter API Key**: Start by entering your Google Gemini API key
2. **Add YouTube URL**: Paste the URL of the YouTube video you want to analyze
3. **Wait for Processing**: The system will extract and process the video transcript
4. **Start Chatting**: Ask questions about the video content and get AI-powered answers

### Supported YouTube URL Formats
- `https://youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/watch?v=VIDEO_ID&other_params`

## 📡 API Endpoints

### Backend REST API

- **POST** `/verify-api-key`
  - Validates the provided Gemini API key
  - Body: `{"api_key": "your-api-key"}`

- **POST** `/process-video`
  - Processes a YouTube video and creates vector embeddings
  - Body: `{"api_key": "your-key", "youtube_url": "video-url"}`

- **POST** `/chat`
  - Handles chat messages and returns AI responses
  - Body: `{"api_key": "your-key", "message": "your-question", "youtube_url": "video-url"}`

## 🧠 How RAG Works

1. **Video Processing**: YouTube transcript is extracted and split into semantic chunks
2. **Embeddings**: Text chunks are converted to vector embeddings using HuggingFace models
3. **Vector Storage**: Embeddings are stored in FAISS vector database for similarity search
4. **Query Processing**: User questions are embedded and similar content is retrieved
5. **AI Response**: Relevant context is sent to Gemini AI to generate accurate answers

## 🎨 UI Features

- **Glassmorphism Design**: Modern frosted glass effects with backdrop blur
- **Gradient Backgrounds**: Beautiful color gradients throughout the interface
- **Responsive Layout**: Works seamlessly on desktop and mobile devices
- **Loading States**: Visual feedback during API calls and processing
- **Error Handling**: User-friendly error messages and validation
- **Keyboard Shortcuts**: Enter key support for quick interactions

## 🔧 Configuration

### Environment Variables (Optional)
Create a `.env` file in the backend directory:
```env
TMPDIR=/path/to/your/temp/directory
```

### Customization Options
- **Chunk Size**: Modify `chunk_size` in `split_transcript()` method
- **Embedding Model**: Change the HuggingFace model in `create_vector_store()`
- **Gemini Model**: Update the model version in `answer_from_gemini()`

## 🚨 Troubleshooting

### Common Issues

1. **Disk Space Error**
   ```bash
   # Set custom temporary directory
   export TMPDIR=~/tmp
   mkdir -p ~/tmp
   ```

2. **API Key Validation Fails**
   - Ensure your Gemini API key is valid and active
   - Check your internet connection

3. **Video Processing Fails**
   - Verify the YouTube URL format is correct
   - Ensure the video has captions/transcript available

4. **CORS Issues**
   - Make sure backend server is running on port 5000
   - Check if frontend is making requests to correct backend URL



---
