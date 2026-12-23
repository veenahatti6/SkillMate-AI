# ✨ SkillMate AI

### Your Personal AI Learning and Career Companion

SkillMate AI is a Generative AI-powered chatbot designed to help students, freshers and job seekers improve their technical knowledge, interview skills, coding abilities, English communication and resume writing.

## 🌐 Live Demo

🚀 **Try SkillMate AI:** https://skillmate-ai-veena.streamlit.app

🔗 **GitHub Repository:** https://github.com/veenahatti6/SkillMate-AI

## 🎯 Project Objective

The objective of this project is to build an interactive, user-friendly AI assistant that supports learning and career development through personalized conversations.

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
- 🌐 Cloud Deployment - Access the application online through Streamlit Community Cloud.

## 📸 Application Screenshots

### 1. Home Page

The welcome dashboard provides easy access to different AI workspace modes.

![Home Page](screenshots/home.png)

### 2. Learning Mode

Learn technical concepts through simple explanations and practical examples.

![Learning Mode](screenshots/learning.png)

### 3. Interview Mode

Practice interview questions and prepare for job opportunities.

![Interview Mode](screenshots/interview.png)

### 4. Coding Assistant

Understand programming concepts, generate code and resolve coding errors.

![Coding Assistant](screenshots/coding.png)

### 5. English Coach

Improve English grammar, sentence formation and communication skills.

![English Coach](screenshots/english.png)

### 6. Resume Assistant

Get assistance with professional resume writing and career preparation.

![Resume Assistant](screenshots/resume.png)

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
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Application deployment |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[AI Mode Selection]
    C --> D[System Prompt]
    B --> J[User Question]
    J --> E[LangChain]
    D --> E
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
4. LangChain sends the prompt and conversation history to the model through the Groq API.
5. The model generates a response.
6. Streamlit displays the response.
7. Conversation history is maintained during the session.
8. The user can download the conversation or start a new chat.

## 📂 Project Structure

```text
Chatbots/
├── .streamlit/
│   └── config.toml
├── screenshots/
│   ├── home.png
│   ├── learning.png
│   ├── interview.png
│   ├── coding.png
│   ├── english.png
│   └── resume.png
├── .env.example
├── .gitignore
├── app.py
├── streamlit_app.py
├── skillmate.py
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/veenahatti6/SkillMate-AI.git
```

### 2. Open the project folder

```powershell
cd SkillMate-AI
```

Open the project in VS Code.

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Configure the API key

Create a Groq API key at:

https://console.groq.com/keys

Copy `.env.example` to a new file named `.env`.

```powershell
Copy-Item .env.example .env
```

Add your own API key:

```env
GROQ_API_KEY=your_api_key_here
```

Never share or upload your actual API key.

### 7. Run the application

```powershell
python -m streamlit run skillmate.py
```

Open the local URL displayed in the terminal.

## ☁️ Cloud Deployment

SkillMate AI is deployed using Streamlit Community Cloud.

| Configuration | Details |
|---------------|---------|
| Platform | Streamlit Community Cloud |
| Repository | veenahatti6/SkillMate-AI |
| Branch | main |
| Main Application File | skillmate.py |
| API Key Management | Streamlit Secrets |

### Live Application

https://skillmate-ai-veena.streamlit.app

The application can be accessed directly through a web browser without installing Python or other dependencies.

## 🔐 Security

- API keys are managed using environment variables.
- Sensitive files are excluded from GitHub using `.gitignore`.
- Streamlit Secrets is used for cloud deployment.
- The `.env.example` file provides a safe configuration template.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Generative AI application development
- Large Language Model integration
- Prompt engineering
- Conversation memory management
- API integration
- Streamlit application development
- Environment variable management
- HTML and CSS customization
- Git and GitHub version control
- Cloud application deployment
- Debugging and troubleshooting

## 🔮 Future Enhancements

- Voice-based interaction
- PDF document question answering using RAG
- Resume analysis using uploaded documents
- Multilingual support
- Interview performance evaluation
- Persistent conversation history
- User authentication
- Personalized learning roadmaps

## ⚠️ Limitations

- AI-generated responses may occasionally contain incorrect information.
- Conversation history is maintained within the current session.
- Application availability depends on cloud resources and Groq API usage limits.

## 👩‍💻 Developer

**Veena Hatti**

MCA Graduate | Aspiring AI and Data Science Professional

**GitHub:** https://github.com/veenahatti6

## ⭐ Acknowledgements

Built using Python, LangChain, Streamlit, Groq and GPT-OSS.

This project was developed as part of my hands-on learning journey in Generative AI.

---

⭐ If you find this project useful, feel free to star the repository and share your feedback!
