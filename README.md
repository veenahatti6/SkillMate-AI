# ✨ SkillMate AI

### Your Personal AI Learning and Career Companion

SkillMate AI is a Generative AI-powered chatbot designed
to help students, freshers and job seekers improve their
technical knowledge, interview skills, coding abilities,
English communication and resume writing.

## 🎯 Project Objective

The objective of this project is to build an interactive,
user-friendly AI assistant that supports learning and
career development through personalized conversations.

## 🚀 Key Features

- 📖 Learning Mode - Understand technical concepts in simple English.
- 💼 Interview Mode - Practice technical and HR interview questions.
- 💻 Coding Mode - Understand code and solve programming errors.
- 🗣️ English Coach - Improve grammar and communication skills.
- 📄 Resume Mode - Get resume writing assistance.
- 🧠 Conversation Memory - Remember previous messages within a session.
- ➕ New Chat - Start a fresh conversation.
- 📥 Download Chat - Export conversation history.
- 🎨 Attractive UI - Modern interface with pastel colors.

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Streamlit | Interactive user interface |
| LangChain | LLM integration and conversation handling |
| Groq API | Cloud-based AI inference |
| GPT-OSS | Large Language Model |
| HTML & CSS | User interface customization |
| Python-dotenv | Environment variable management |
| Prompt Engineering | Mode-specific AI responses |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[AI Mode Selection]
    C --> D[System Prompt]
    D --> E[LangChain]
    F[Conversation History] --> E
    E --> G[Groq API]
    G --> H[GPT-OSS Model]
    H --> I[AI Response]
    I --> B
    I --> F
```

## ⚙️ How It Works

1. The user selects an AI mode.
2. The user enters a question.
3. A mode-specific system prompt guides the AI.
4. LangChain sends the prompt and conversation history
   to the model through the Groq API.
5. The model generates a response.
6. Streamlit displays the response.
7. Conversation history is maintained during the session.

## 📂 Project Structure

```text
Chatbots/
├── .streamlit/
│   └── config.toml
├── .env.example
├── .gitignore
├── app.py
├── streamlit_app.py
├── skillmate.py
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### 1. Open the project folder

Open the downloaded project in VS Code.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure the API key

Create a Groq API key at:

https://console.groq.com/keys

Copy `.env.example` to a new file named `.env`.

Add your own API key:

```env
GROQ_API_KEY=your_api_key_here
```

Never share or upload your actual API key.

### 6. Run the application

```powershell
python -m streamlit run skillmate.py
```

Open the local URL displayed in the terminal.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Generative AI application development
- Large Language Model integration
- Prompt engineering
- Conversation memory management
- API integration
- Streamlit application development
- Environment variable management
- UI customization

## 🔮 Future Enhancements

- Voice-based interaction
- PDF document question answering using RAG
- Resume analysis using uploaded documents
- Multilingual support
- Interview performance evaluation
- Persistent conversation history
- Cloud deployment

## 👩‍💻 Developer

**Veena Hatti**

MCA Graduate | Aspiring AI and Data Science Professional

## ⭐ Acknowledgements

Built using Python, LangChain, Streamlit, Groq and GPT-OSS.

This project was developed as part of my hands-on
learning journey in Generative AI.